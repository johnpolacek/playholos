# Game-region census: provenance

Retrieved September 26, 2026 from VizieR's TAP service. `query-url.txt` preserves the census query and `match-query-url.txt` the full-catalog position query used only for cross-matching. The responses live in `.cache/` (`gcns-100ly.csv`, `gcns-all-positions.csv`) with `hygdata_v41.csv`; `scripts/prepare-neighborhood.py` turns them into `data/neighborhood.bin` and `data/neighborhood-meta.json`. Builds do not fetch data.

**The game’s 326 ly census,** added 2026-10-29: every GCNS object within 100 pc, 301,387 objects (300,098 Gaia, 1,289 Hipparcos supplement), in `data/gcns-326ly.bin` and `data/gcns-326ly-meta.json`. CDS was unreachable that day, so the full GCNS (331,312 rows, matching the paper) came from ESA’s Gaia archive, `external.gaiaedr3_gcns_main_1`, as `.cache/gcns-all.csv`. The query is in `esa-query-adql.txt`, and the Hipparcos parallaxes query in `esa-hip-query-adql.txt`, saved as `.cache/hip-gaia-parallax.csv`. Build: `python3 scripts/prepare-neighborhood.py 326 .cache/gcns-all.csv data/gcns-326ly`.

**Each star’s motion,** added 2026-11-12: the proper motion and parallax of every GCNS object, 331,312 rows, from ESA’s Gaia archive, since CDS was unreachable again. Saved as `.cache/gcns-all-motions.csv`, with the query in `esa-motions-query-adql.txt`. The same build writes `data/gcns-326ly-drift.bin`, a byte a star in the census’s own order: its speed across our sky in km/s.

## Sources

- **Gaia Catalogue of Nearby Stars** (GCNS): Gaia Collaboration, Smart et al. (2021), *Gaia Early Data Release 3: The Gaia Catalogue of Nearby Stars*, A&A 649, A6, [doi:10.1051/0004-6361/202039498](https://doi.org/10.1051/0004-6361/202039498); VizieR J/A+A/649/A6, table `table1c`. Credit: ESA, Gaia DPAC.
- **HYG 4.1**, David Nash / Astronexus, CC BY-SA 4.0: Hipparcos stars that Gaia does not measure, and landmark names.

## License

Gaia data are distributed under **CC BY-NC 3.0 IGO** ([ESA terms](https://www.cosmos.esa.int/web/esdc/terms-and-conditions)). Non-commercial use with the credit line above is permitted. **Any commercial use, including a paid game, requires prior authorization from ESA** (data.licences@esa.int). HYG remains CC BY-SA 4.0.

## Method

- **Census:** every GCNS object whose median Galactic position (`xcoord50`, `ycoord50`, `zcoord50`, parsecs) lies within 100 ly of the Sun: 9,281 objects. Distance is the length of that position vector; `Dist50` is not used because VizieR rounds it to four digits in kiloparsecs.
- **Bright-star supplement:** GCNS contains nothing brighter than G ≈ 2.1 within this radius, so Sirius, Vega, Alpha Centauri A and B, Arcturus, and others are absent. A HYG star with a Hipparcos number and a HYG distance within 100 ly is added when no GCNS object anywhere in the catalog (out to 100 pc) matches it, and Gaia’s own parallax for that Hipparcos star, if it has one, doesn’t put it outside: 203 stars. Matching moves the HYG J2000.0 position to J2016.0 with its proper motion, then accepts the nearest GCNS object within 60″ whose magnitude is plausible (V − G between −1.0 and 4.5) and, beyond 3″, whose distance agrees within 35%. The magnitude test stops a bright star from matching a faint neighbor, such as Aldebaran and the 12th-magnitude object 31″ from it.
- **Gaia’s distance decides at the edge:** added 2026-10-29. Gaia EDR3’s parallaxes for Hipparcos stars (`gaiaedr3.hipparcos2_best_neighbour`) overrule Hipparcos. It dropped 10 stars from the 100 ly census, such as HIP 21000, an F8 star Hipparcos put at 35 ly and Gaia at 662 ly. At 35 ly it would be about 100 times too faint for its type. In the 326 ly census it keeps out about 1,600 stars that Gaia places just beyond the edge, outside the GCNS.
- **Not supplemented:** HYG entries without Hipparcos astrometry. An unmatched faint Gliese entry is more often a duplicate component or a mis-estimated distance than a star Gaia missed.
- **Photometry for map styling:** Gaia G is converted to an approximate V with the Riello et al. (2021) G − V polynomial in BP − RP, and BP − RP to an approximate B − V along the dwarf sequence. Missing colors assume BP − RP of 0.3 for likely white dwarfs (`WDprob` > 0.5) and 2.5 otherwise. These values set point size and tint only.
- **Landmarks:** 17 well-known stars, positioned from their Gaia counterpart when one exists and from HYG otherwise; `neighborhood-meta.json` records which.

## Limits

- The census misses the faintest brown dwarfs, which are too faint for Gaia at these distances, and some close binaries without a Gaia solution.
- Objects are counted individually, so binary and multiple components count separately. The count is of objects, not systems.
- Distances are Gaia parallax estimates with their own uncertainty; positions are at epoch J2016.0 (Gaia) or J2000.0 (HYG supplement). Proper motion is not animated.
- No planets or civilizations are included. Homes in the game are invented planets around these real stars.

## Next catalog migration

Reviewed October 1, 2026. Keep these inputs pinned until Gaia DR4 is released and validated. *DR4 arrived December 2, 2026. Done as below, under Gaia DR4. The DR3 inputs stay pinned for the game.* [ESA's planned DR4 specification](https://www.cosmos.esa.int/web/gaia/dr4) includes 66 months of observations, improved multiple-star models and special bright-star astrometry. This is an upcoming data source, not an update already applied to this census.

Before adopting it:

- Cross-match identities across releases. A Gaia source ID can change, so do not join only on the old ID.
- Reconcile positions and proper motions at a common epoch. DR4 uses J2017.5, while this census mixes J2016.0 and J2000.0.
- Recheck the Hipparcos supplement against the new bright-star and multiple-star solutions, including duplicate components and uncertainty at the region boundary.
- Count catalog objects separately from gravitationally bound systems. Apply host and orbital-stability constraints before reporting eligible civilization sites.
- Preserve confirmed companions, candidate planets, exclusion limits and invented worlds as distinct records, with study dates, uncertainties and assumptions.
- Version the rebuilt catalog. Existing cohorts retain their starting catalog. Later discoveries constrain future cohorts.

The [game concept's research baseline](../../HOLOS_GAME_CONCEPT.md#research-baseline-october-1-2026) records the relevant 2026 studies. This atlas census still contains no generated planetary systems.

## Gaia DR4, 2026-12-03

Gaia DR4 came out on December 2, 2026. Its census was fetched the next day from ESA’s Gaia archive, schema `gaiadr4`, by `calcs/fetch_dr4.py`. Every query is in `esa-dr4-adql.txt`. The raw census, about a million rows with a parallax of 30 mas or more at 5 sigma, lives in `.cache/dr4/`. What the build uses is kept in `dr4/`:

- `dr4/census-100ly.csv`: the DR4 census within 100 ly, 9,310 objects, each with its census ID, DR4 and DR3 source IDs, where its values came from, and DR4’s own astrometry at J2017.5.
- `dr4/dr3-neighbourhood-gcns.csv`: every GCNS object’s DR4 neighbours, from `gaiadr4.dr3_neighbourhood`.
- `dr4/nss-recovered.csv`: parallaxes for binaries gaia_source lost, from the NSS tables.
- `dr4/flame-xp-55ly.csv`, `dr4/flame-rvs-55ly.csv`: DR4’s FLAME for the census within 55 ly.
- `dr4/nearest-stars-dynamics.csv.gz`, `dr4/bright-source-astrometry.csv`, `dr4/bh-two-body-orbit.csv`: three DR4 tables whole.
- `dr4/exoplanet-candidates-50ly.csv` and `dr4/candidates-50ly/`: the 31 candidates within 50 ly and every orbit and mass row DR4 has for them.

Build: `python3 calcs/fetch_dr4.py`, then `python3 calcs/census_dr4.py`, then `python3 calcs/hosts.py`, which writes `data/hosts-50ly-dr4.csv`. `HOLOS_CATALOG=dr3 python3 calcs/hosts.py` rebuilds the old list. `python3 calcs/census_dr4.py systems` counts objects and bound systems in both releases.

**Versions.** Since 2026-12-03 the game draws its worlds from DR4: `data/hosts-50ly-dr4.csv` is the list every calc reads unless `HOLOS_CATALOG=dr3` is set. The DR3 census, the GCNS, and `data/hosts-50ly.csv` stay exactly as they were, as a record. The move rewrote the shipped seeds in place, since only test games had been played on them. From here a rebuild that changes the list gets new seeds, so a game keeps the catalog it began with. The atlas’s 100 ly and 326 ly skies are not rebuilt yet.

### The migration checklist, as done

- **Identities.** No join on a bare source ID. Each GCNS object is followed through `dr3_neighbourhood`, probable matches only, one to one. 357 matches the table missed are repaired by magnitude and position, most of them binaries whose motion DR4 lost, an issue ESA lists. A DR4 source with no GCNS match joins only under a strict test, and goes by its DR4 ID.
- **Epochs.** DR4 positions move from J2017.5 back to J2016.0 along DR4’s motion, the GCNS’s epoch. HYG’s Hipparcos stars stay at J2000.0, as before.
- **The Hipparcos supplement.** Rechecked against DR4’s bright-star table and its binary solutions. Alpha Centauri A has no DR4 source, Alpha Centauri B’s has a negative parallax, and Muphrid has no DR3 match to follow into DR4, so all three stay. DR4’s colours saturate brighter than about G 3, so there a star’s kind comes from its spectral type.
- **Objects and systems.** Within 50 ly, 1,159 objects in 1,021 bound systems, where DR3 gave 1,157 in 1,020.
- **Distinct records.** DR4’s planet and companion candidates are kept as candidates, in their own files, apart from confirmed planets, which still come from NASA’s archive. Nothing DR4 found is a world in the game.
- **Versioned.** As above.

Full findings, and the choices left to the owner, are in [HOLOS_RESEARCH.md](../../HOLOS_RESEARCH.md#gaia-dr4-december-2026).
