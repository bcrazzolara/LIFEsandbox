import os as _os

from phringe.core.sources.planet import Planet
from phringe.io.sed_loader import SEDLoader
from phringe.core.sources.star import Star
from phringe.core.sources.exozodi import Exozodi


# Star parameters: TESS Input Catalog (TIC 94945758), queried via config/catalogue.py on 2026-09-14.
# (Franson et al. 2023 give Teff = 6130 +- 60 K, R = 1.25 +- 0.06 Rsun, M = 1.20 +- 0.06 Msun.)
star = Star(
    name='AF Lep',
    distance='26.8564 pc',
    mass='1.2899999618530273 Msun',
    radius='1.077 Rsun',
    temperature='6409.4 K',
    right_ascension='5.451323 hourangle',
    declination='-11.900963 deg',
)


# AF Lep hosts a known debris disk, so the HOSTS median below is probably wrong for it. Check before use.
exozodi = Exozodi(
    level=3.0,  # not target-specific -- HOSTS survey median, review this
    inclination='0 deg',  # unconstrained -- review this
    raan='0 deg',  # unconstrained -- review this
)


# Planet spectrum: ATMO 2020 (Phillips et al. 2020) model, Teff=800 K, log(g)=5.0, absolutely scaled (factor 1.194e-20) by a
# fit to two bands: Keck/NIRC2 L' = 14.87 +- 0.15 (Franson et al. 2023, https://arxiv.org/abs/2302.05420) and
# JWST/NIRCam F444W = 14.93 +- 0.15 (Franson et al. 2024, https://arxiv.org/abs/2406.09528). A single-band anchor doesn't
# work for this planet: the equilibrium-chemistry model has too much CH4 in L', so it is 1.2 mag too bright in F444W when
# scaled to L' (implied R = 1.67 Rjup). The two-band fit leaves residuals of -/+0.60 mag and implies R = 1.27 Rjup, in
# line with the retrieval below. The real atmosphere is cloudy, metal-rich and in chemical disequilibrium with log g ~ 3.7;
# the local ATMO grid only has log g = 5.0 and cloud-free CEQ chemistry -- see atmo_spectra.py.
sed_loader_af_lep_b = SEDLoader(
    path_to_file=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'af_lep_b.txt'),
    sed_units='W/m2/um',
    wavelength_units='um',
    observed_planet_radius='14.24 Rearth',
    observed_host_star_distance='26.8564 pc',
)

# Planet parameters: the archive temperature (1400 K) and radius (13.0 Rearth) were replaced with Teff = 800 +- 100 K (value
# adopted by Franson et al. 2024 from forward modelling and retrievals) and R = 1.27 Rjup (their retrieval:
# Teff = 803 K, log g = 3.65, R = 1.27 +0.07/-0.05 Rjup). The mass is the dynamical mass, 2.8 +0.6/-0.5 Mjup (Zhang et al. 2023).
# Orbital elements are from the NASA Exoplanet Archive (pscomppars); Zhang et al. give a = 8.2 +1.3/-1.7 au.
af_lep_b = Planet(
    sed_loader=sed_loader_af_lep_b,
    name='AF Lep b',
    propagate_orbit=False,
    mass='889.9 Mearth',  # 2.8 Mjup
    radius='14.24 Rearth',  # 1.27 Rjup
    temperature='800.0 K',
    semi_major_axis='8.996 au',
    eccentricity=0.015,
    inclination='57.5 deg',
    argument_of_periapsis='121.0 deg',
    raan='0 deg',  # not available from the catalogue -- review this
    true_anomaly='0 deg',  # not available from the catalogue -- review this
)
