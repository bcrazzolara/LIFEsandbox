import os as _os

from phringe.core.sources.planet import Planet
from phringe.io.sed_loader import SEDLoader
from phringe.core.sources.star import Star
from phringe.core.sources.exozodi import Exozodi


# YSES 1 = TYC 8998-760-1.
# Star parameters: TESS Input Catalog (TIC 449888653), queried via config/catalogue.py on 2026-09-14.
star = Star(
    name='TYC 8998-760-1',
    distance='94.6177 pc',
    mass='0.7400000095367432 Msun',
    radius='1.019 Rsun',
    temperature='4664.0 K',
    right_ascension='13.420035 hourangle',
    declination='-64.939080 deg',
)


# WARNING: this system has a known/resolved circumstellar disk -- the default exozodi level below
# is almost certainly wrong for it. Look up a real disk brightness estimate before using this.
exozodi = Exozodi(
    level=3.0,  # not target-specific -- HOSTS survey median, review this
    inclination='0 deg',  # unconstrained -- review this
    raan='0 deg',  # unconstrained -- review this
)


# Only planet c is included. YSES 1 b (~14 Mjup, 1.7" separation, ~2600 K -- above the ATMO grid's 2000 K limit) has no
# spectrum yet.

# Planet spectrum: ATMO 2020 (Phillips et al. 2020) model, Teff=1240 K, log(g)=5.0, absolutely scaled (factor 1.328e-21) to
# NACO L' = 16.29 +- 0.21 (star 8.27 + contrast 8.02 +- 0.21 mag, Bohn et al. 2020, https://arxiv.org/abs/2007.10991).
# The scale factor implies R = 1.49 Rjup at 94.6 pc, within Bohn's 1.1 +0.6/-0.3 Rjup. The planet is very red (L7.5, cloudy,
# log g ~ 3.5), and the cloud-free log g = 5.0 model does not reproduce its near-IR: compared to Bohn's SPHERE fluxes it is
# 2.7x too bright in K1, 10x in H and 34x in J. L' is kept as the anchor because it is the closest measured band to LIFE's
# wavelength range. The model also lacks the 8-10 um silicate cloud feature seen in this planet (Hoch et al. 2025, JWST)
# -- see atmo_spectra.py.
sed_loader_tyc_8998_760_1_c = SEDLoader(
    path_to_file=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'tyc_8998_760_1_c.txt'),
    sed_units='W/m2/um',
    wavelength_units='um',
    observed_planet_radius='12.3299 Rearth',
    observed_host_star_distance='94.6177 pc',
)

# Planet parameters: NASA Exoplanet Archive (pscomppars), i.e. Bohn et al. 2020: Teff = 1240 +160/-170 K,
# R = 1.1 +0.6/-0.3 Rjup, M = 6 +- 1 Mjup. Semi-major axis = projected separation; orbit is unconstrained.
tyc_8998_760_1_c = Planet(
    sed_loader=sed_loader_tyc_8998_760_1_c,
    name='TYC 8998-760-1 c',
    propagate_orbit=False,
    mass='1906.98 Mearth',
    radius='12.3299 Rearth',
    temperature='1240.0 K',
    semi_major_axis='320.0 au',
    eccentricity=0.0,  # not available from the catalogue -- review this
    inclination='0 deg',  # not available from the catalogue -- review this
    raan='0 deg',  # not available from the catalogue -- review this
    argument_of_periapsis='0 deg',  # not available from the catalogue -- review this
    true_anomaly='0 deg',  # not available from the catalogue -- review this
)
