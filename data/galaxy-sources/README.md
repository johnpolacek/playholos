# Adopted galaxy observations

Retrieved January 1, 2027. v1.1.3 changed two of the ten pinned records. The SMC’s distance moved from Cioni (2000) to Graczyk et al. (2014), 18.965 ± 0.054 mag, which our own Graczyk et al. (2020) override still replaces. WLM got a new proper motion from Warfield et al. (2026), which nothing here uses. Every value the atlas and game draw is unchanged. v1.1.2 had left every pinned row and value unchanged from v1.1.1. These files pin the inputs so builds and regeneration work offline.

## Local Volume Database

[Andrew B. Pace, Local Volume Database v1.1.3](https://github.com/apace7/local_volume_database/releases/tag/v1.1.3), released December 2, 2026, CC0. See the [database paper](https://arxiv.org/abs/2411.07424) and [field documentation](https://local-volume-database.readthedocs.io/en/latest/usage.html).

`lvdb-v1.1.3-subset.csv` retains selected rows and measurement/reference columns of the release's `comb_all.csv`. The ten YAML files are unmodified per-object records from `https://raw.githubusercontent.com/apace7/local_volume_database/v1.1.3/data_input/{key}.yaml`. They preserve comments and provenance absent from the combined table.

Coordinates are ICRS/J2000 RA and declination in degrees. `rhalf` is the projected half-light **semi-major axis**, in arcminutes. Ellipticity is `1 − b/a`; position angle is measured north through east. Missing values are not zero. Different tracer populations can have different centers, especially in the Magellanic Clouds.

The generator computes distance in kpc as `10^((μ − 10)/5)` and transforms both modulus error endpoints independently. It does not use the combined table's derived distance-error columns, which can contain zero despite nonzero modulus uncertainty. The resulting distance interval is generally asymmetric. Reported errors do not capture every possible cross-method systematic.

Two direct-distance overrides retain published statistical and systematic terms:

- LMC: **49.59 ± 0.09 (stat) ± 0.54 (sys) kpc**, [Pietrzyński et al. (2019)](https://arxiv.org/abs/1903.08096).
- SMC: **62.44 ± 0.47 (stat) ± 0.81 (sys) kpc**, [Graczyk et al. (2020)](https://arxiv.org/abs/2010.08754), replacing LVDB's Graczyk et al. (2014) distance, which v1.1.3 adopted in place of Cioni (2000).

Errors are combined in quadrature for display, with both originals preserved. This is an adopted compilation, not a guarantee that every estimate is the latest or uniquely preferred measurement.

## RC3 contours

`rc3-m31.tsv` and `rc3-m33.tsv` are original VizieR query responses for [de Vaucouleurs et al. (1991), RC3, CDS VII/155](https://cdsarc.cds.unistra.fr/viz-bin/ReadMe/VII/155?format=html). Query template:

`https://cdsarc.cds.unistra.fr/viz-bin/asu-tsv?-source=VII/155/rc3&-c=M31&-c.rs=10&-out=name,PGC,D25,e_D25,R25,e_R25,PA`

Use M33 for the second object. `D25` is log10 of the major-axis diameter in units of 0.1 arcminutes; `R25` is log10 of the major/minor axis ratio. Semi-major axis in arcminutes is `10^D25 / 20`, and `b/a = 10^(−R25)`. Quoted log errors remain in the generated records. These B-band 25 mag/arcsec² contours differ from half-light ellipses and are not total galaxy boundaries.

## 2MASS Redshift Survey

`2mrs/2mrs.tsv` is the original VizieR response for [Huchra et al. (2012), J/ApJS/199/26](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=J/ApJS/199/26), table3, retrieved November 1, 2026 from the Harvard mirror. Query:

`https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJS/199/26/table3&-out.max=unlimited&-out=RAJ2000,DEJ2000,cz,Ktmag&-oc.form=dec`

`scripts/prepare-2mrs.py` turns it into `data/2mrs.bin`: each galaxy at its speed over H0 = 70 km/s per Mpc, in the atlas frame, for the simulation's view of the universe we can see.

## Planck's first light

`planck/ESA_Planck_CMB2018_equirectangular_HR.png` is ESA's [Planck CMB map in equirectangular projection](https://sci.esa.int/web/planck/-/60505-planck-s-cosmic-microwave-background-equirectangular-projection), 6350 × 3175, Planck Legacy release 2018, retrieved November 1, 2026. Galactic coordinates, the center in the middle, longitude growing to the left. © ESA and the Planck Collaboration. `assets/planck_cmb.jpg` is it shrunk for the game:

`sips -s format jpeg -s formatOptions 60 -z 800 1600 data/galaxy-sources/planck/ESA_Planck_CMB2018_equirectangular_HR.png --out assets/planck_cmb.jpg`

## Rendering and regeneration

Run `python3 scripts/prepare-galaxies.py` to rebuild `data/galaxies.json`, then `npm run build`. No network or third-party Python packages are required.

Only complete measured semi-major axis, ellipticity, and position angle sets produce outlines. IC 10 and SMC lack complete sets, so neither receives an invented ellipse. Outlines are tangent-plane projections at the adopted distance, with physical semi-axes `d × tan(angular semi-axis)`. They do not reconstruct inclination, thickness, spiral arms, or far-side structure. Gold segments show the reported distance interval along the Sun-to-object direction. Other structural errors remain in source records; they are not rendered as confidence bands.
