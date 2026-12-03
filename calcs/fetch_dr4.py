"""Download what the Gaia DR4 census and hosts need into .cache/dr4/. Run once: python3 calcs/fetch_dr4.py

Gaia DR4 came out on 2 December 2026. Fetched 2026-12-03 from ESA's Gaia archive, every query logged in
data/neighborhood-sources/esa-dr4-adql.txt, the small results copied to data/neighborhood-sources/dr4/.

- The census: every gaia_source object with a parallax of 30 mas or more, 108.7 ly, measured to 5 sigma. The archive
  stops a job at 50,000 rows and about a minute in launch week, so the sky is read in 192 tiles by source_id, which
  holds each source's HEALPix cell. A tile that fills is split in four.
- About 3 million binaries have no parallax in gaia_source, a known issue ESA lists on release day. Theirs come from
  the non-single-star tables, as ESA's own query gives them.
- Identities: gaiadr4.dr3_neighbourhood, both ways. A source ID can change between releases, so never join on it alone.
- FLAME ages and luminosities from gaiadr4.ap_xp, and from gaiadr4.ap_rvs where a star has RVS spectra.
- The 10 pc dynamics table, the bright-star solutions, the black hole pairs, and the exoplanet candidates with their
  orbit and mass solutions.
Builds read the cached files and never fetch.
"""
import csv, concurrent.futures as cf, time, urllib.parse, urllib.request
from pathlib import Path
import census_dr4

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / '.cache' / 'dr4'
TAP = 'https://gea.esac.esa.int/tap-server/tap/sync'
ROW_LIMIT = 50000
CENSUS_COLS = ('source_id, ra, dec, ref_epoch, parallax, parallax_error, pmra, pmdec, phot_g_mean_mag, phot_bp_mean_mag, '
               'phot_rp_mean_mag, ruwe, astrometry_origin, astrometric_params, tentative_parallax_bias, '
               'unreliable_astrometry, unreliable_g_photometry, radial_velocity, teff, logg, classprob_dsc_combmod_star')
CENSUS = f'SELECT {CENSUS_COLS} FROM gaiadr4.gaia_source WHERE parallax >= 30 AND parallax_over_error >= 5'
# ESA's known issue, 2 December 2026: binaries whose astrometry came from the NSS pipeline lost it in gaia_source.
RECOVER = ("SELECT gs.source_id, gs.astrometry_origin, t.solution_type, t.parallax, t.parallax_error, t.pmra, t.pmdec "
           "FROM gaiadr4.gaia_source AS gs JOIN gaiadr4.nss_two_body_orbit AS t ON t.source_id = gs.source_id "
           "WHERE gs.parallax IS NULL AND gs.astrometry_origin = 'nss_two_body_orbit' AND t.parallax >= 30 UNION "
           "SELECT gs.source_id, gs.astrometry_origin, a.solution_type, a.parallax, a.parallax_error, a.pmra, a.pmdec "
           "FROM gaiadr4.gaia_source AS gs JOIN gaiadr4.nss_acceleration_astro AS a ON a.source_id = gs.source_id "
           "WHERE gs.parallax IS NULL AND gs.astrometry_origin = 'nss_acceleration_astro' AND a.parallax >= 30")

def sync(query, tries=5):
    """One synchronous ADQL query, CSV text back. Retries: the archive drops jobs under launch-week load."""
    for attempt in range(tries):
        try:
            body = urllib.request.urlopen(urllib.request.Request(TAP, data=urllib.parse.urlencode(
                {'REQUEST': 'doQuery', 'LANG': 'ADQL', 'FORMAT': 'csv', 'QUERY': query}).encode()), timeout=900).read().decode()
            if body.startswith('<'): raise RuntimeError(body[:400])
            return body
        except Exception as e:
            print(f'  retry {attempt + 1}: {str(e)[:120]}'); time.sleep(15 * (attempt + 1))
    raise RuntimeError(f'query failed: {query[:200]}')

def save(name, query):
    if (CACHE / name).exists(): print(f'{name}: cached'); return
    body = sync(query); (CACHE / name).write_text(body)
    print(f'{name}: {body.count(chr(10)) - 1} rows')

def by_ids(name, ids, template, chunk=800):
    """A query over a list of source_ids, in chunks. template has {ids}."""
    if (CACHE / name).exists(): print(f'{name}: cached'); return
    header, rows = None, []
    for i in range(0, len(ids), chunk):
        lines = sync(template.format(ids=','.join(ids[i:i + chunk]))).splitlines()
        header, rows = lines[0], rows + lines[1:]
    (CACHE / name).write_text('\n'.join([header] + rows) + '\n')
    print(f'{name}: {len(rows)} rows')

def tile(i, level=2):
    """One HEALPix tile of the census, split in four when it fills. source_id // 2**35 is the level-12 cell."""
    step = 2 ** 35 * 4 ** (12 - level)
    path = CACHE / 'tiles' / f'L{level}_{i:05d}.csv'
    if path.exists(): return [path]
    try:
        body = sync(f'{CENSUS} AND source_id >= {i * step} AND source_id < {(i + 1) * step}', tries=2)
    except RuntimeError:
        if level >= 7: raise
        body = None                                         # the bulge: too slow whole, so split it too
    if body is None or body.count('\n') - 1 >= ROW_LIMIT:
        return [p for k in range(4) for p in tile(4 * i + k, level + 1)]
    path.write_text(body); return [path]

def census():
    out = CACHE / 'census-100ly.csv'
    if out.exists(): print('census-100ly.csv: cached'); return
    (CACHE / 'tiles').mkdir(parents=True, exist_ok=True)
    with cf.ThreadPoolExecutor(4) as ex: paths = [p for ps in ex.map(tile, range(12 * 4 ** 2)) for p in ps]
    rows, header = [], None
    for p in sorted(paths):
        lines = p.read_text().splitlines(); header = lines[0]; rows += lines[1:]
    out.write_text('\n'.join([header] + rows) + '\n')
    print(f'census-100ly.csv: {len(rows)} rows from {len(paths)} tiles')

def ids_of(name, col='source_id', where=lambda r: True):
    return sorted({r[col] for r in csv.DictReader((CACHE / name).open()) if r[col] and where(r)})

def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    census()
    save('nss-recovered.csv', RECOVER)
    by_ids('nss-recovered-source.csv', ids_of('nss-recovered.csv'), f'SELECT {CENSUS_COLS} FROM gaiadr4.gaia_source WHERE source_id IN ({{ids}})')
    # Forward, for what could be new to the census: calcs/census_dr4.py's test for a newcomer, loosened a little.
    near = ids_of('census-100ly.csv', where=census_dr4.newcomer) + ids_of('nss-recovered.csv')
    by_ids('dr3-neighbourhood.csv', near, 'SELECT source_id, dr3_source_id, angular_distance, magnitude_difference, '
           'proper_motion_propagation, probable_match FROM gaiadr4.dr3_neighbourhood WHERE source_id IN ({ids})')
    # The other way: every GCNS object within 100 ly, so a star DR4 lost, or moved out, is seen as such.
    gcns = sorted({r['GaiaEDR3'] for r in csv.DictReader((ROOT / '.cache' / 'gcns-100ly.csv').open())})
    by_ids('dr3-neighbourhood-gcns.csv', gcns, 'SELECT n.source_id, n.dr3_source_id, n.angular_distance, n.magnitude_difference, '
           'n.probable_match, a.parallax, a.parallax_error, a.phot_g_mean_mag FROM gaiadr4.dr3_neighbourhood AS n '
           'LEFT JOIN gaiadr4.gaia_source AS a ON a.source_id = n.source_id WHERE n.dr3_source_id IN ({ids})')
    # Repair. A GCNS object with no probable match, or a match with no parallax, is looked up by every DR4 ID the
    # neighbourhood table offers for it, and by its own number, which may be its DR4 ID too: tested, never assumed.
    # ESA's known issue: a binary whose proper motion went missing was propagated wrong, so its match was missed.
    nb = {}
    for r in csv.DictReader((CACHE / 'dr3-neighbourhood-gcns.csv').open()): nb.setdefault(r['dr3_source_id'], []).append(r)
    prob = {k for k, rs in nb.items() if any(r['probable_match'] == 'true' for r in rs)}
    repair = sorted({k for k in gcns if k not in prob} | {r['source_id'] for k in gcns if k not in prob for r in nb.get(k, [])} |
                    {r['source_id'] for rs in nb.values() for r in rs if r['probable_match'] == 'true' and not r['parallax']})
    by_ids('repair-source.csv', repair, f'SELECT {CENSUS_COLS} FROM gaiadr4.gaia_source WHERE source_id IN ({{ids}})')
    for t in ('nss_two_body_orbit', 'nss_two_body_orbit_supp', 'nss_acceleration_astro', 'nss_acceleration_astro_supp', 'nss_multiple_orbits', 'nss_multiple_orbits_supp'):
        by_ids(f'repair-{t}.csv', repair, f"SELECT source_id, solution_type, parallax, parallax_error, pmra, pmdec, '{t}' AS nss_table FROM gaiadr4.{t} WHERE source_id IN ({{ids}})")
    lost = sorted(set(gcns) - set(ids_of('dr3-neighbourhood-gcns.csv', 'dr3_source_id')))
    by_ids('gcns-unmatched-dr3.csv', lost, 'SELECT source_id, ra, dec, parallax, phot_g_mean_mag FROM gaiadr3.gaia_source WHERE source_id IN ({ids})')
    # Hipparcos stars: DR3's best neighbour, then on to DR4 through the neighbourhood table.
    # Hipparcos stars within 60 ly by HYG's distance: DR3's best neighbour by Hipparcos number, then on to DR4.
    hyg = sorted({r['hip'] for r in csv.DictReader((ROOT / '.cache' / 'hygdata_v41.csv').open())
                  if r['hip'] and r['dist'] and 0 < float(r['dist']) <= 60 / 3.261563777})
    hip_q = 'SELECT original_ext_source_id AS hip, source_id AS dr3_source_id FROM gaiadr3.hipparcos2_best_neighbour WHERE original_ext_source_id IN ({ids})'
    if not (CACHE / 'hip-dr3.csv').exists():
        (CACHE / 'hip-dr3.csv').write_text(sync(hip_q.format(ids=','.join(hyg)))); print(f'hip-dr3.csv: {len(hyg)} Hipparcos stars asked')
    by_ids('hip-dr4.csv', ids_of('hip-dr3.csv', 'dr3_source_id'), 'SELECT n.source_id, n.dr3_source_id, n.probable_match, a.parallax, '
           'a.parallax_error, a.phot_g_mean_mag, a.astrometry_origin FROM gaiadr4.dr3_neighbourhood AS n '
           'LEFT JOIN gaiadr4.gaia_source AS a ON a.source_id = n.source_id WHERE n.dr3_source_id IN ({ids})')
    # FLAME only for what can be in the census within 55 ly: GCNS objects' DR4 matches, and the strict newcomers.
    close = lambda r: r['parallax'] and float(r['parallax']) >= 60
    within = sorted(set(ids_of('dr3-neighbourhood-gcns.csv', where=close)) |
                    set(ids_of('census-100ly.csv', where=lambda r: close(r) and census_dr4.newcomer(r, strict=True))) | set(ids_of('nss-recovered.csv', where=close)))
    by_ids('flame-xp.csv', within, 'SELECT source_id, age_flame, age_flame_lower, age_flame_upper, mass_flame, lum_flame, '
           'lum_flame_lower, lum_flame_upper, evolstage_flame, flags_flame FROM gaiadr4.ap_xp WHERE source_id IN ({ids})')
    by_ids('flame-rvs.csv', within, 'SELECT source_id, age_flame_spec, age_flame_spec_lower, age_flame_spec_upper, mass_flame_spec, '
           'lum_flame_spec, evolstage_flame_spec, flags_flame_spec FROM gaiadr4.ap_rvs WHERE source_id IN ({ids})')
    save('nearest.csv', 'SELECT * FROM gaiadr4.nearest_stars_dynamics')
    save('bright.csv', 'SELECT * FROM gaiadr4.bright_source_astrometry')
    save('bh.csv', 'SELECT * FROM gaiadr4.bh_two_body_orbit')
    save('exoplanet-candidates.csv', 'SELECT e.*, g.parallax, g.ra, g.dec, g.phot_g_mean_mag FROM gaiadr4.gaia_exoplanet_candidates AS e '
         'LEFT JOIN gaiadr4.gaia_source AS g ON g.source_id = e.source_id')
    exo = ids_of('exoplanet-candidates.csv')
    by_ids('exo-astrometry.csv', exo, 'SELECT source_id, ra, dec, parallax, parallax_error, pmra, pmdec FROM gaiadr4.all_source_astrometry WHERE source_id IN ({ids})')
    by_ids('exo-nss2body.csv', exo, 'SELECT source_id, solution_type, period, period_error, eccentricity, eccentricity_error, parallax, '
           'parallax_error, semi_major_axis, semi_major_axis_error, inclination, mass_ratio, significance, gof, flags, astrometric_jitter '
           'FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ({ids})')
    near_exo = sorted(set(ids_of('exoplanet-candidates.csv', where=lambda r: r['parallax'] and float(r['parallax']) >= 65.2)) |
                      set(ids_of('exo-astrometry.csv', where=lambda r: r['parallax'] and float(r['parallax']) >= 65.2)) |
                      set(ids_of('exo-nss2body.csv', where=lambda r: r['parallax'] and float(r['parallax']) >= 65.2)))
    for t in ('nss_two_body_orbit_supp', 'nss_orbital_alternative_validation_criteria_k1_a0', 'nss_orbital_alternative_validation_criteria_k1_a23',
              'nss_acceleration_astro', 'nss_acceleration_astro_supp', 'nss_masses', 'nss_masses_supp', 'nss_multiple_orbits',
              'rv_constrained_single_systems', 'rv_combined_orbital_solutions'):
        by_ids(f'near-{t}.csv', near_exo, f'SELECT * FROM gaiadr4.{t} WHERE source_id IN ({{ids}})')

if __name__ == '__main__':
    main()
