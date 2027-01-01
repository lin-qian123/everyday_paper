"""Recompute the values in the 2027-01-02 reading notes with Python's standard library."""
import csv
import json
import math
from pathlib import Path
from statistics import fmean

base = Path(__file__).resolve().parent


def table(filename):
    with (base / filename).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


# Kishimura et al. Tables I and II. Divisors inferred from the table scale.
volumes = []
for row in table("mo-cell.csv"):
    a, b, c, beta, reported, divisor = (
        float(row[k]) for k in ("a_A", "b_A", "c_A", "beta_deg", "V_table_A3", "divisor_inferred")
    )
    volume = a*b*c*math.sin(math.radians(beta))/divisor
    volumes.append(dict(ns=int(row["delay_ns"]), reported=reported, calculated=volume,
                        calculated_minus_reported=volume-reported))

# Zhang et al. Supplementary Table S3. Last column and subtraction of rounded
# d values are different estimates. The two sets must not be conflated.
lines = table("quartz-s3.csv")
assert len(lines) == 33
spacing = {}
for sample in ("Z-cut", "quartzite", "all"):
    rows = [r for r in lines if sample in ("all", r["sample"])]
    d = [float(r["diff_table_A"]) for r in rows]
    diffs = [float(r["d_cal_A"]) - float(r["d_obs_A"]) for r in rows]
    spacing[sample] = dict(n=len(rows), mean_abs_A=fmean(map(abs, d)),
                           max_abs_A=max(map(abs, d)), mean_abs_from_rounded_A=fmean(map(abs, diffs)),
                           differing_last_digits=sum(abs(x-y) > 0.0005 for x, y in zip(d, diffs)))


def harmonic_scales(wavelength_um):
    # SI constants, Cao & Edwards v2, normalized B0=N=1
    omega = 2*math.pi*299792458/(wavelength_um*1e-6)
    m, e, eps = 9.1093837e-31, 1.602176634e-19, 8.8541878e-12
    return dict(B_T=m*omega/e, nc_cm3=m*eps*(omega/e)**2/1e6)


counts = [1024, 224, 73, 9, 1]
results = {
    "MoO3_A3": volumes,
    "MoO3_25_vs_0_percent": {k: 100*(volumes[-1][k]/volumes[0][k]-1) for k in ("reported", "calculated")},
    "quartz_S3": spacing,
    "quartz_5.6_to_12_ns_volume_change_percent": 100*(42.45/44.33-1),
    "CLIP": {"daily_need_at_10_Hz": 86400*10, "2um_per_day": 2*1440/2,
             "75um_per_day": 102*54*1440/3, "minimum_fraction_75um": 864000/(102*54*480),
             "cost_ratio_to_inspection": 2.47/0.22, "relative_diameter_tolerance_percent": 100/3000},
    "Cao_unit_scales": {str(u): harmonic_scales(u) for u in (0.8, 1, 10.6)},
    "Caplan_charge_ratio_cutoff": 2.15**3,
    "Lin_argon": {"cells": counts, "remaining_bits": list(map(math.log2, counts)),
                  "bits_supplied": [math.log2(a/b) for a, b in zip(counts, counts[1:])],
                  "10pct_density_error_bits": math.log2(3)},
}
print(json.dumps(results, ensure_ascii=False, indent=2))
