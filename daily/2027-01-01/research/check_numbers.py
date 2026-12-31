"""From this directory, run python check_numbers.py to regenerate the JSON."""
from pathlib import Path
import csv
import json
from math import radians, sqrt, tan, isclose

base = Path(__file__).resolve().parent
out = {}
with (base / 'w-integrals.csv').open() as stream:
    for row in csv.DictReader(stream):
        a, b, c, d = (float(row[k]) for k in
                      ['old_1n', 'old_2n', 'evaluated_1n', 'evaluated_2n'])
        assert isclose(a + b, float(row['old_tot']))
        assert isclose(c + d, float(row['evaluated_tot']))
        assert isclose(a + 2*b, c + 2*d)
        out[row['isotope']] = {
            'D1_percent_eq12': 100 * (a - c) / c,
            'D2_percent_eq13': 100 * (d - b) / b,
            'change_1n_eval_minus_old_MeV_mb': round(c - a, 2),
            'change_2n_eval_minus_old_MeV_mb': round(d - b, 2),
            'both_multiplicity_weighted_integrals_MeV_mb': round(a + 2*b, 2),
            'total_events_change_percent_relative_to_old': 100 * ((c+d)/(a+b)-1)
        }

# Qin et al., case 2. Following the paper's approximate emittance formula.
gamma = 1 + 32.5 / 938.272088
beta = sqrt(1 - gamma**-2)
half = radians(1.7 / 2)
out['protons'] = {
    'beta_at_32_5_MeV': beta,
    'diameter_mm_62mm_free_drift': 2 * 62 * tan(half),
    'beta_r_theta_mm_mrad': beta * 0.002 * half * 1000,
    'integrated_protons_15_9_to_37_MeV': 2.2e-9 / 1.602176634e-19,
    'uncertainty_from_charge_only': 0.4e-9 / 1.602176634e-19
}
out['SAXS'] = {
    'pixel_threshold_ratio': 3 / 0.04,
    'tiles_per_512_by_1024_image': 4 * 8 + 3 * 3 * 7,
    'length_nm_at_q_0_45_inverse_nm': 2 * 3.141592653589793 / 0.45
}
out['G4PLASMA'] = {
    'point_count': 7 * 2000,
    'table2_max_fraction': 0.0237653 / 100,
    'minimum_steps_1mm_full_traversal': 1000 / 0.25,
    'plotted_incident_energies_per_density': (100 - 10) + 1
}
out['betatron'] = {
    'count_ratio': 2.24 / 1.48,
    'energy_median_ratio': 144 / 75,
    'mean_photon_energy_ratio_assuming_same_windows': 2.74 / (2.24 / 1.48),
    'axis_offset_degrees': [a-b for a, b in zip([1, 35, 87, 146], [0, 45, 90, 135])]
}
out['spin'] = {
    'reference_electron_abs_Ez_ratio': 2.42 / 0.87,
    'reference_electron_gamma_ratio': 6.33 / 3.62,
    'reference_electron_sz_increment_ratio': 0.18 / 0.97
}
(base / 'static_arithmetic.json').write_text(json.dumps(out, indent=2) + '\n')
