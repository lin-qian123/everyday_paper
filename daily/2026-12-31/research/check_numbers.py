"""Run with python from any directory. Requires the local Poppler layout text for table II."""
from pathlib import Path
from math import pi, log2, isclose
import json
import re

here = Path(__file__).resolve().parent
pdf_text = (here.parent / "pdfs" / "nb.txt").read_text(encoding="utf-8")
# PRC 114, 064621, DOI 10.1103/l8lx-jr9h, table II (p.10), CC BY 4.0.
# Footnote a identifies setup 2. Values and uncertainties in microbarns.
table = pdf_text.split("TABLE II. Experimental")[1].split("Data obtained at setup 2")[0]
rows = re.findall(r"^(\d{2}\.\d)(a?) +(\d{3}) +(\d\d)\b", table, re.M)
assert len(rows) == 37 and len(set(v[0] for v in rows)) == 29
assert [v[0] for v in rows if v[1]] == [
    "42.4", "42.4", "60.4", "60.4", "80.5", "80.5"
]
out = ["table_row,endpoint_MeV,setup,flux_averaged_cross_section_ub,reported_uncertainty_ub"]
for i, (energy, flag, sigma, error) in enumerate(rows, 1):
    out.append(f"{i},{energy},{2 if flag else 1},{sigma},{error}")
(here / "nb-table-ii.csv").write_text("\n".join(out) + "\n", encoding="utf-8")

# ArXiv:2612.46931v1 pp. 2, 5–8. Compare constant per-shot yield, repetition rate
# and identical EOB convention. No assumptions about dispensing or clinical use.
half_min = 109.77
after_60 = 5.9 * 2 ** (-60 / half_min)
after_12h = 8.1 * (1 - 2 ** (-720 / half_min)) / (1 - 2 ** -1)
assert 4.03 < after_60 < 4.05 and 16.02 < after_12h < 16.04
assert isclose(5.9 * 2 ** (-log2(5.9 / 5.1)), 5.1)
edges = [5 * (i / 8) ** (2 / 3) for i in range(9)]
result = {
    "nb": {"rows": len(rows), "endpoints": len(set(v[0] for v in rows)),
           "fraction_after_30_min": 2 ** (-30 / 51.1)},
    "f18": {"half_life_min": half_min, "measurement_Bq": [5.0, 0.6],
            "EOB_Bq": 5.9, "reported_after_60_min_Bq": 5.1,
            "computed_after_60_min_Bq": after_60,
            "minutes_to_5_1_Bq": half_min * log2(5.9 / 5.1),
            "projected_at_one_half_life_MBq": 8.1,
            "reported_after_12_h_MBq": 53, "fixed_yield_after_12_h_MBq": after_12h,
            "fixed_yield_saturation_MBq": 8.1 * 2,
            "experiment_Hz": 87 / (45 * 60), "cylinder_uL": pi * 5**2 * 0.2,
            "area_ratio_only": pi * 5**2 / 190},
    "uv": {"bunch_J_12pC_at_30GeV": 12e-12 * 30e9,
           "fraction_from_figure_4": 0.4 / 45, "ideal_30_stages_GeV": 30 * 30},
    "phase": {"fraction_experimental_to_simulated": [-20 / -40, 25 / 100],
              "six_periods_ns": 6 / 2.85, "sampling_intervals": 6 / 2.85 * 20,
              "plasma_width_mm": 25 * 0.4},
    "bnct": {"n_unknowns": 8 * 45, "edges_cm": edges, "outer_width_cm": edges[-1] - edges[-2]},
    "cap": {"all_points": 226 + 118 + 142 + 1965, "continuum_points": 151 + 98 + 135 + 1448,
            "gold_share_in_continuum": 1448 / (151 + 98 + 135 + 1448)},
}
(here / "static_arithmetic.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
