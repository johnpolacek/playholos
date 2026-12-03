"""Gaia DR4's census within 100 ly, in the shape calcs/hosts.py reads. Run after calcs/fetch_dr4.py:
python3 calcs/census_dr4.py

Writes .cache/gcns-100ly-dr4.csv, the columns of .cache/gcns-100ly.csv plus GaiaDR4 and Source, .cache/dr4/flame-50ly.csv,
and data/neighborhood-sources/dr4/census-100ly.csv, the rows with DR4's own fields, kept in the repo. 2026-12-03.

DR4 has no nearby-star catalog of its own yet, and its gaia_source is not clean this close: within 50 ly it holds about
113,000 sources with a parallax at 10 sigma, where the GCNS found 1,152 objects. Almost all are faint, poorly fit, or
barely moving, as a star that near never is. So the census is built from identity:

- Every GCNS object is followed to DR4 through gaiadr4.dr3_neighbourhood, probable matches only, one to one. A source
  ID can change between releases, so no join is made on a bare ID. When DR4 measures it, DR4's astrometry is used. When
  DR4 puts it past 108 ly with a good parallax, it leaves. When DR4 has no usable parallax for it, the GCNS's stays.
- A DR4 source no GCNS object matches is a newcomer only if it passes newcomer(): parallax at 10 sigma, a sky speed
  of 5 km/s or more, a clean fit (RUWE under 1.4) or an orbit from the NSS tables, not a source-environment detection,
  and brighter than G 19 unless its fit is clean. Each one within 50 ly is listed in HOLOS_RESEARCH.md.
- Each object keeps its DR3 ID as its census ID when it has one, so the ages, young stars, scorched pairs and planets
  keyed on DR3 IDs still find it. A newcomer goes by its DR4 ID.
- Epoch. DR4 gives positions at J2017.5. They move back to J2016.0 along DR4's own proper motion, the epoch of the
  GCNS and of every match downstream. The Hipparcos stars stay at J2000.0, as before.
- Parallax. DR4's tentative_parallax_bias is subtracted where given. At 30 mas and up it is under 0.1 mas.
- About 3 million binaries lost their parallax in gaia_source, a known issue. Those take it from the NSS tables.
- Of each pair closer than 120 mas, a known DR4 duplicate, the better measured one stays.
- White dwarfs: the GCNS's WDprob where the DR3 match has one. Otherwise below the main sequence by Gaia's colours.
"""
import csv, math, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / '.cache'
DR4 = CACHE / 'dr4'
OUT_REPO = ROOT / 'data' / 'neighborhood-sources' / 'dr4' / 'census-100ly.csv'
LY_PC = 3.261563777
PC_100LY = 100 / LY_PC
EPOCH, TO = 2017.5, 2016.0
# ICRS to Galactic, the IAU matrix, as scripts/prepare-catalog.py.
ROT = ((-.0548755604, -.8734370902, -.4838350155), (.4941094279, -.4448296300, .7469822445), (-.8676661490, -.1980763734, .4559837762))

def num(v): return float(v) if v not in ('', None) else None
def true(v): return v in ('true', 'True', '1', 't')

def newcomer(r, strict=False):
    """Could this DR4 source be a real neighbor no GCNS object matches? strict=False is the looser test fetch_dr4.py
    cross-matches on, so nothing that passes the strict one is missed."""
    p, e = num(r['parallax']), num(r['parallax_error'])
    if p is None or not e or p < 32 or p < 10 * e: return False
    vt = 4.74 * math.hypot(num(r['pmra']) or 0, num(r['pmdec']) or 0) / p
    g, ruwe = num(r['phot_g_mean_mag']) or 99, num(r['ruwe']) or 99
    nss = r['astrometry_origin'] in ('nss_two_body_orbit', 'nss_multiple_orbits', 'nss_acceleration_astro') or bool(r.get('recovered_from'))
    if r['astrometry_origin'] == 'gaia_source_environment' or true(r.get('unreliable_astrometry', '')): return False
    if not strict: return vt >= 3 and (g < 19 or ruwe < 1.4)
    return vt >= 5 and (ruwe < 1.4 or nss) and (g < 19 or ruwe < 1.4)

NSS = ('nss_two_body_orbit', 'nss_two_body_orbit_supp', 'nss_multiple_orbits', 'nss_multiple_orbits_supp', 'nss_acceleration_astro', 'nss_acceleration_astro_supp')

def raw():
    """DR4 rows by source ID: the census query, the rows looked up to repair matches, and parallaxes and motions from
    the NSS tables where gaia_source lost them. ESA's own query covers two of the NSS tables. All six are read here,
    the best measured parallax first."""
    out = {r['source_id']: r for r in csv.DictReader((DR4 / 'repair-source.csv').open())}
    out.update({r['source_id']: r for r in csv.DictReader((DR4 / 'nss-recovered-source.csv').open())})
    out.update({r['source_id']: r for r in csv.DictReader((DR4 / 'census-100ly.csv').open())})
    nss = collections.defaultdict(list)
    for r in csv.DictReader((DR4 / 'nss-recovered.csv').open()): nss[r['source_id']].append(dict(r, nss_table=r['astrometry_origin']))
    for t in NSS:
        for r in csv.DictReader((DR4 / f'repair-{t}.csv').open()): nss[r['source_id']].append(r)
    for sid, r in out.items():
        if r['parallax'] and r['pmra']: continue
        fits = sorted((n for n in nss.get(sid, []) if n['parallax'] and n['parallax_error']), key=lambda n: float(n['parallax_error']))
        if fits:
            n = fits[0]
            out[sid] = dict(r, parallax=n['parallax'], parallax_error=n['parallax_error'], pmra=n['pmra'] or r['pmra'], pmdec=n['pmdec'] or r['pmdec'],
                            recovered_from=f"{n['nss_table']} {n['solution_type']}")
    return out

def matches(path):
    """Probable DR3 to DR4 matches, one to one, closest first."""
    rows = sorted((r for r in csv.DictReader(path.open()) if true(r['probable_match'])),
                  key=lambda r: (float(r['angular_distance'] or 1e9), abs(float(r['magnitude_difference'] or 0))))
    d3, d4 = {}, {}
    for r in rows:
        if r['dr3_source_id'] in d3 or r['source_id'] in d4: continue
        d3[r['dr3_source_id']], d4[r['source_id']] = r['source_id'], r
    return d3, d4

def white_dwarf(g_abs, bp_rp):
    """Below the main sequence: the white dwarf sequence lies 5 to 8 magnitudes under it in Gaia's colours."""
    return bp_rp is not None and g_abs > 9.0 + 3.0 * bp_rp

def place(ra, dec, plx, pmra, pmde, epoch):
    """Position at J2016.0 and Galactic x, y, z in parsecs."""
    if pmra is not None:
        dt = TO - epoch
        ra += pmra * dt / 3.6e6 / math.cos(math.radians(dec)); dec += pmde * dt / 3.6e6
    d = 1000 / plx
    a, b = math.radians(ra), math.radians(dec)
    eq = (d * math.cos(b) * math.cos(a), d * math.cos(b) * math.sin(a), d * math.sin(b))
    return ra, dec, d, tuple(sum(m * v for m, v in zip(row, eq)) for row in ROT)

def main():
    gcns = {r['GaiaEDR3']: r for r in csv.DictReader((CACHE / 'gcns-100ly.csv').open())}
    rows = raw()
    g3, _ = matches(DR4 / 'dr3-neighbourhood-gcns.csv')
    gaia4 = {r['source_id']: r for r in csv.DictReader((DR4 / 'dr3-neighbourhood-gcns.csv').open())}
    _, f4 = matches(DR4 / 'dr3-neighbourhood.csv')
    out, repo, tally = [], [], collections.Counter()

    def add(rid, r, source, wd, dr3=''):
        plx = float(r['parallax']) - (num(r.get('tentative_parallax_bias')) or 0)
        ra, dec, d, (x, y, z) = place(float(r['ra']), float(r['dec']), plx, num(r['pmra']), num(r['pmdec']), float(r.get('ref_epoch') or EPOCH))
        if d > PC_100LY: return False
        g, bp, rp = num(r['phot_g_mean_mag']), num(r['phot_bp_mean_mag']), num(r['phot_rp_mean_mag'])
        if wd == '' and g is not None:
            wd = '1.0' if white_dwarf(g + 5 * math.log10(plx / 100), bp - rp if bp and rp else None) else '0.0'
        out.append(dict(GaiaEDR3=rid, RA_ICRS=f'{ra:.9f}', DE_ICRS=f'{dec:.9f}', Plx=f'{plx:.5f}', e_Plx=r['parallax_error'],
                        pmRA=r['pmra'], pmDE=r['pmdec'], Gmag=r['phot_g_mean_mag'], BPmag=r['phot_bp_mean_mag'], RPmag=r['phot_rp_mean_mag'],
                        RUWE=r['ruwe'], GCNSprob='', WDprob=wd, Dist16='', Dist50=f'{d / 1000:.7f}', Dist84='',
                        xcoord50=f'{x:.5f}', ycoord50=f'{y:.5f}', zcoord50=f'{z:.5f}', GaiaDR4=r['source_id'], Source=source))
        repo.append(dict(census_id=rid, dr4_source_id=r['source_id'], dr3_source_id=dr3, source=source, ra_j2017_5=r['ra'], dec_j2017_5=r['dec'],
                         parallax=r['parallax'], parallax_error=r['parallax_error'], tentative_parallax_bias=r.get('tentative_parallax_bias', ''),
                         pmra=r['pmra'], pmdec=r['pmdec'], g=r['phot_g_mean_mag'], bp=r['phot_bp_mean_mag'], rp=r['phot_rp_mean_mag'],
                         ruwe=r['ruwe'], astrometry_origin=r.get('astrometry_origin', ''), recovered_from=r.get('recovered_from', ''),
                         distance_ly=f'{d * LY_PC:.4f}'))
        return True

    nb = collections.defaultdict(list)
    for r in csv.DictReader((DR4 / 'dr3-neighbourhood-gcns.csv').open()): nb[r['dr3_source_id']].append(r)
    claimed = set(g3.values())

    def repaired(sid, g):
        """A match the neighbourhood table missed. Accepted when the magnitudes agree within 0.3 and either DR4 lost the
        source's proper motion, ESA's known issue that spoils the propagation, or the positions agree within 1 arcsecond
        once the GCNS position is carried to J2017.5. Same number or not, the position decides."""
        offers = [r['source_id'] for r in nb.get(sid, [])] + [sid]
        for dr4 in offers:
            r = rows.get(dr4)
            if r is None or dr4 in claimed or not r['phot_g_mean_mag'] or not g['Gmag']: continue
            if abs(float(r['phot_g_mean_mag']) - float(g['Gmag'])) > 0.3: continue
            ra = float(g['RA_ICRS']) + (num(g['pmRA']) or 0) * (EPOCH - TO) / 3.6e6 / math.cos(math.radians(float(g['DE_ICRS'])))
            dec = float(g['DE_ICRS']) + (num(g['pmDE']) or 0) * (EPOCH - TO) / 3.6e6
            sep = 3600 * math.hypot((float(r['ra']) - ra) * math.cos(math.radians(dec)), float(r['dec']) - dec)
            lost_motion = not any(x['source_id'] == dr4 and x['parallax'] and x['parallax'] != '' for x in nb.get(sid, [])) and r.get('recovered_from')
            if sep < 1.0 or (lost_motion and sep < 3.0):
                claimed.add(dr4); return dr4
        return None

    # 1. Every GCNS object, followed to DR4.
    for sid, g in gcns.items():
        dr4 = g3.get(sid) or repaired(sid, g)
        if dr4 and sid not in g3: tally['gcns, match repaired'] += 1
        r = rows.get(dr4)
        if r is not None and num(r['parallax']) and float(r['parallax']) >= 10 * float(r['parallax_error']):
            tally['gcns, DR4 astrometry' if add(sid, r, 'dr4', g['WDprob'], sid) else 'gcns, moved past 100 ly by DR4'] += 1
            continue
        a = gaia4.get(dr4, {})
        if dr4 and a.get('parallax') and float(a['parallax']) < 30 and float(a['parallax']) >= 10 * float(a['parallax_error'] or 1e9):
            tally['gcns, moved past 100 ly by DR4'] += 1; continue
        # No usable DR4 parallax: the GCNS's measurement stands, at its own J2016.0.
        tally['gcns, no DR4 parallax: DR3 kept' if dr4 else 'gcns, no DR4 match: DR3 kept'] += 1
        out.append(dict(g, GaiaDR4=dr4 or '', Source='dr3' if dr4 else 'dr3-unmatched'))
        repo.append(dict(census_id=sid, dr4_source_id=dr4 or '', dr3_source_id=sid, source='dr3' if dr4 else 'dr3-unmatched',
                         parallax=g['Plx'], parallax_error=g['e_Plx'], pmra=g['pmRA'], pmdec=g['pmDE'], g=g['Gmag'], bp=g['BPmag'],
                         rp=g['RPmag'], ruwe=g['RUWE'], distance_ly=f"{float(g['Dist50']) * 1000 * LY_PC:.4f}"))
    # 2. Newcomers: DR4 sources no GCNS object matched, held to the strict test.
    taken = {o['GaiaDR4'] for o in out if o['GaiaDR4']}
    for sid, r in rows.items():
        if sid in taken or not newcomer(r, strict=True): continue
        m = f4.get(sid)
        if add(sid, r, 'dr4-new', '', m['dr3_source_id'] if m else ''): tally['new in DR4'] += 1
    # Duplicates within 120 mas among the newcomers and the rest: the newcomer goes.
    cells = collections.defaultdict(list)
    for o in out: cells[(round(float(o['RA_ICRS']) * 100), round(float(o['DE_ICRS']) * 100))].append(o)
    dup = set()                                       # by DR4 source, never by census ID, which a newcomer may share
    for o in out:
        if o['Source'] != 'dr4-new': continue
        ra, dec = float(o['RA_ICRS']), float(o['DE_ICRS'])
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for p in cells[(round(ra * 100) + dx, round(dec * 100) + dy)]:
                    if p is not o and p['Source'] != 'dr4-new' and \
                            3600e3 * math.hypot((float(p['RA_ICRS']) - ra) * math.cos(math.radians(dec)), float(p['DE_ICRS']) - dec) < 120:
                        dup.add(o['GaiaDR4'])
    out = [o for o in out if not (o['Source'] == 'dr4-new' and o['GaiaDR4'] in dup)]
    repo = [o for o in repo if not (o['source'] == 'dr4-new' and o['dr4_source_id'] in dup)]
    tally['new in DR4'] -= len(dup)
    out.sort(key=lambda r: float(r['Dist50'])); repo.sort(key=lambda r: float(r['distance_ly']))
    fields = list(next(iter(gcns.values()))) + ['GaiaDR4', 'Source']
    with (CACHE / 'gcns-100ly-dr4.csv').open('w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=fields); w.writeheader(); w.writerows(out)
    OUT_REPO.parent.mkdir(parents=True, exist_ok=True)
    with OUT_REPO.open('w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(repo[0]), restval=''); w.writeheader(); w.writerows(repo)
    # FLAME, filed under each object's census ID. DR4's XP FLAME luminosities are not used: on release they put 61 Cygni B
    # at 0.63 Suns, where it is about 0.09, and differ from DR3's by over 10% for 46 of 100 K hosts and 408 of 709 M
    # hosts, some K dwarfs landing near 0.8 Suns. FLAME's luminosity scales with distance squared, so each star keeps
    # DR3's, carried to DR4's distance. Ages, used only to test F and G stars, are DR4's: there the two agree in light.
    # Both readings are logged in HOLOS_RESEARCH.md, Gaia DR4, for the owner to pick. A newcomer gets no FLAME light,
    # and hosts.py falls back on its absolute magnitude, as for any star FLAME skipped.
    d3 = {r['source_id']: r for r in csv.DictReader((CACHE / 'gaia-flame-50ly.csv').open())}
    x4 = {r['source_id']: r for r in csv.DictReader((DR4 / 'flame-xp.csv').open())}
    dist3 = {k: math.dist((0, 0, 0), (float(g['xcoord50']), float(g['ycoord50']), float(g['zcoord50']))) for k, g in gcns.items()}
    cols = ['source_id', 'age_flame', 'age_flame_lower', 'age_flame_upper', 'mass_flame', 'lum_flame', 'lum_flame_dr4', 'evolstage_flame', 'flags_flame']
    flame = []
    for o in out:
        rid, dr4 = o['GaiaEDR3'], o['GaiaDR4']
        old, new = d3.get(rid, {}), (x4.get(dr4, {}) if o['Source'] not in ('dr3', 'dr3-unmatched') else {})
        if not old and not new: continue
        lum = old.get('lum_flame', '')
        if lum and rid in dist3: lum = f"{float(lum) * (float(o['Dist50']) * 1000 / dist3[rid]) ** 2:.6g}"
        src = new or old
        flame.append(dict(source_id=rid, age_flame=src.get('age_flame', ''), age_flame_lower=src.get('age_flame_lower', ''),
                          age_flame_upper=src.get('age_flame_upper', ''), mass_flame=src.get('mass_flame', ''), lum_flame=lum,
                          lum_flame_dr4=new.get('lum_flame', ''), evolstage_flame=src.get('evolstage_flame', ''), flags_flame=src.get('flags_flame', '')))
    with (DR4 / 'flame-50ly.csv').open('w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(flame)
    n50 = sum(float(o['Dist50']) * 1000 <= 50 / LY_PC for o in out)
    print(f'DR4 census within 100 ly: {len(out)} objects, {n50} within 50 ly. GCNS had {len(gcns)}.')
    for k, v in sorted(tally.items()): print(f'  {k}: {v}')
    print(f'  {len(dup)} newcomers dropped as duplicates, {sum(bool(o.get("recovered_from")) for o in repo)} parallaxes from the NSS tables.')

if __name__ == '__main__' and len(__import__('sys').argv) == 1:
    main()

def systems(catalog):
    """Objects and bound systems within 50 ly: calcs/hosts.py's bound-pair test, run on every object, white and brown
    dwarfs too, with pairs joined into systems. Hipparcos stars count as objects. Run: python3 calcs/census_dr4.py systems"""
    import importlib, os, sys
    os.environ['HOLOS_CATALOG'] = catalog
    sys.path.insert(0, str(ROOT / 'calcs'))
    import hosts; importlib.reload(hosts)
    objs = hosts.stars()
    pairs = hosts.companions([dict(o, kind=o['kind'] or 'any') for o in objs])
    parent = {o['id']: o['id'] for o in objs}
    def root(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for a, ps in pairs.items():
        for o, _ in ps: parent[root(a)] = root(o['id'])
    sizes = collections.Counter(collections.Counter(root(o['id']) for o in objs).values())
    return len(objs), sum(sizes.values()), dict(sorted(sizes.items()))

if __name__ == '__main__' and len(__import__('sys').argv) > 1 and __import__('sys').argv[1] == 'systems':
    for c in ('dr3', 'dr4'):
        n, s, sizes = systems(c)
        print(f'{c}: {n} objects within 50 ly in {s} systems. Systems by number of members: {sizes}')
