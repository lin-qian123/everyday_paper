"""Recompute arithmetic from published scalars only. No fitting or simulations."""
import json
from math import atan, degrees, pi, sqrt, cos, radians
from statistics import mean, pstdev

# Feng v3 pp. 3–5, 7, 13, 16. The angle-specific yields share data.
yields = [7.22e7, 7.22e7, 6.88e7]
neut = dict(
    inferred_laser_J_if_same_shot=3.45e8 / 8.33e6,
    relative_peak_error=0.92 / 8.33,
    LiF_array_to_planar_on_axis=3.93 / 1.78,
    LiD_to_LiF_on_axis=7.13 / 3.93,
    LiD_peak_to_on_axis=8.33 / 7.13,
    solid_angle_sr=2 * pi * (1 - cos(radians(20))),
    effective_width_um=5 * pi / 2,
    theta_deg=degrees(atan((6.4 - 1) / (2 * 6))),
    mean_10um=mean(yields), sigma_10um=pstdev(yields),
    CV_percent_from_rounded_values=100 * pstdev(yields) / mean(yields),
)
# Psikal, Fiedorowicz section 2 and Zenodo 22877499. 2D areas, no overlap.
xe = dict(
    gas_ne_over_nc=7 * 2.69e19 / 1.75e21,
    liquid_ne_over_nc=7 * 1.35e22 / 1.75e21,
    hot_ponderomotive_MeV=0.511 * (sqrt(1 + 2.16**2 / 2) - 1),
    diameter_nm_from_input=[2 * r * 800 for r in (0.625, 0.3125)],
    small_area_ratio_input_vs_text=(500 / 250)**2,
    small_to_large_total_area_inputs=86 * 0.5**2 / 22,
    small_to_large_total_area_paper=86 * 0.25**2 / 22,
)
# An et al. Eqs. 5, 10, 11, 21–27. Photon energies in eV, lengths in um.
w0, w3 = 1.55, 1.239841984 / 10.6
beta = sqrt(1 - (0.819 / w0)**2)
zr = pi * 32**2 / 10.6
axion = dict(
    two_colour_mass_eV=w0 * sqrt(0.01 * 9 / 2),
    matched_eV=2 * sqrt(w3 * (w0 - w3)),
    signal_eV=w0 - w3, beta=beta, zR_um=zr,
    interaction_um=2 * zr,
    pulse_ps=2 * zr * (1 + beta) / beta / 299.792458,
    shots=30 * 86400, extrapolation=1000 / 2.6,
    sensitivity_penalty_without_extrapolation=(1000 / 2.6)**0.25,
    illustrative_short_limit_GeV_inverse=1.44e-7 * (1000 / 2.6)**0.25,
)
# Nanda et al., printed pp. 4–6. Inverting front fits, not fitting minima.
graphite = dict(
    example_separation_ns=130-10, example_ratio=0.27 / 0.18,
    front_at_0p3_mm_ns=(0.3 / 0.096)**(1 / 0.6),
    relative_A_error_percent=100 * 0.005 / 0.096,
)
print(json.dumps(dict(neut=neut, xe=xe, axion=axion, graphite=graphite), indent=2))
