"""Static arithmetic on the printed OpenMC Table V; no transport rerun."""
from pathlib import Path
import json
import math


def calculate():
    data = [
        ("neutron", -0.2337, 6.93, -0.2414, 5.43),
        ("photon", -0.6236, 4.12, -0.7493, 1.09),
        ("total", -0.8573, 3.57, -0.9907, 1.88),
        ("density", -0.9046, 3.16, -0.9907, 1.88),
    ]
    rows = []
    for name, direct, err_direct, adjoint, err_adjoint in data:
        combined = math.hypot(abs(direct) * err_direct / 100,
                              abs(adjoint) * err_adjoint / 100)
        rows.append({
            "parameter": name, "direct": direct,
            "direct_relative_1sigma_percent": err_direct,
            "openmc": adjoint,
            "openmc_relative_1sigma_percent": err_adjoint,
            "relative_difference_percent_using_direct_denominator":
                100 * abs(adjoint - direct) / abs(direct),
            "independent_combined_absolute_1sigma": combined,
            "difference_over_independent_combined_sigma":
                abs(adjoint - direct) / combined,
        })
    return {
        "scope": "Printed Table V static arithmetic only; no MC, code or input rerun",
        "source": "arXiv2612.18431v1 PDF page20, visual check",
        "formulas": {
            "relative_difference": "100*abs(OpenMC-direct)/abs(direct)",
            "absolute_sigma": "abs(S)*relative_error_percent/100",
            "combined_sigma": "hypot(sigma_direct,sigma_openmc)",
        },
        "caveat": "Independence is a diagnostic assumption; raw batches/covariances unavailable. Not a completed statistical rejection test.",
        "rows": rows,
        "FNS_table_I": {
            "gamma_fraction_of_nuclear_heating_percent": 100 * 2350.2 / 2819.8,
            "electron_fraction_of_gamma_heating_percent": 100 * 2135.2 / 2350.2,
        },
        "FNG_direct_density_vs_sum_percent_using_density_denominator":
            100 * abs(-0.8573 + 0.9046) / 0.9046,
        "PMT_transmission": {
            "ND09_percent_from_stated_attenuation": 100 - 97.69,
            "ND15_percent_from_stated_attenuation": 100 - 99.8,
            "target_optical_chain_percent": [0.05, 0.10],
            "ND15_to_target_transmission_factor": [2, 4],
        },
    }


if __name__ == "__main__":
    destination = Path(__file__).with_name("static_arithmetic.json")
    destination.write_text(json.dumps(calculate(), ensure_ascii=False, indent=2) + "\n")
    print(destination)
