"""Printed-number arithmetic only; no spectral extraction or author model rerun."""
import json
from pathlib import Path
from datetime import datetime
out={'checked_at':datetime.now().astimezone().isoformat(),'scope':'Static arithmetic on printed numbers, not physics/ML/experiment rerun','TNSA_experimental_baseline_MeV_from_32percent':3.3/1.32,'TNSA_PIC_baseline_MeV_from_39percent':3.9/1.39,'TNSA_grid_cells':4160*800*400,'NMI_validation_unique_spectra':10,'NMI_validation_pairs_from_10_spectra':10*9//2,'NMI_optimization_shots':7+53,'NMI_AUC_difference_vs_reference1':.831-.647,'NMI_AUC_difference_vs_reference2':.831-.700,'limits':'AUC differences not significance tests; shared-spectrum pairs not independent; inferred baselines not reconstructed measurements'}
Path(__file__).with_name('static_arithmetic.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
