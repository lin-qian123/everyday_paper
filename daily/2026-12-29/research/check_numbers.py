"""Recompute estimates printed in the three notes with Python's standard library."""
import json
import math
from pathlib import Path

# SI values. CODATA 2022 electron mass and vacuum permittivity, exact e and c.
c, e = 299792458, 1.602176634e-19
epsilon0, me = 8.8541878188e-12, 9.1093837139e-31
lam = 800e-9
nc = epsilon0 * me * (2*math.pi*c/lam)**2 / e**2 / 1e6  # cm^-3
n2 = 4e18
plasma_wavelength = lam * math.sqrt(nc/n2)
laser_length = c * 15e-15
focus = {
    "nc_cm-3": nc,
    "Eq4_vf_over_c_4e18": 1 + n2/(2*nc),
    "lambda_p_um": plasma_wavelength*1e6,
    "Eq6_d0_mm_15fs": (plasma_wavelength + laser_length) * (nc/n2) * 1e3,
    "Eq6_paper_d0_mm": 9.84,
    "Eq7_slip_um_L_mm_6_9_12": [L*1e3*1e18/(2*nc) for L in [6,9,12]],
    "Fig6_min_kinetic_energy_GeV_uz4500_zero_transverse":
        (math.sqrt(1 + 4500**2)-1)*me*c**2/e/1e9,
    "Fig6_ratio_final_energy_to_distance_GV_per_m": [2.60/.033, 2.90/.030],
    "Fig6_case2_selected_energy_proxy_J_using_center": 11.68e-12*2.9e9,
    "case2_proxy_fraction_of_5J": 11.68e-12*2.9e9/5,
    "F_bound_for_45mm": math.sqrt(.045/(16*lam)),
    "5ctau_um_15fs": 5*laser_length*1e6
}

# Table 4. Only for this thermal field, detector and geometry. Independence hypothetical.
pv = [.884, .887, .906]
wire = {
    "Table4_transmission": [1-p for p in pv],
    "Table4_delta_percentage_points_vs_ref": [(p-pv[0])*100 for p in pv[1:]],
    "transmitted_counts_relative_decrease_1vol": 1-(1-pv[2])/(1-pv[0]),
    "u_delta_percentage_points_if_independent": [
        100*.002*math.hypot(p,pv[0]) for p in pv[1:]],
    "Table1_core_area_fraction_if_concentric_circles": (17/20)**2,
    "tensile_change_fraction_add_wire_only": 28.91/27.38-1,
    "tensile_change_fraction_all_changes": 31.7/27.38-1,
}
steel = {
    "nominal_strain_rate_per_s_ignoring_machine_compliance": .3/60/5,
    "S5T12_to_STS316L_YS_ratio_RT": 460/311,
    "S5T12_to_STS316L_UTS_ratio_RT": 676/607,
    "S5T12_to_STS316L_YS_ratio_700C": 292/139,
    "S5T12_and_STS316L_YS_retention_700C": [292/460,139/311],
    "Fig1b_S2_relative_change_in_HV": 153.4/202.4-1
}
if __name__ == "__main__":
    result = {"focus": focus, "wire": wire, "steel": steel}
    Path(__file__).with_name("static_arithmetic.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
