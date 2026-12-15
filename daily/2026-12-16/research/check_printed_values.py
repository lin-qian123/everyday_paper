"""Arithmetic of printed values only; no transport, CFD or PIC simulation."""
import json, math
from pathlib import Path
F=lambda t: .162+.436*math.exp(-t/18.9)+.403*math.exp(-t/1641.5)
d={'scope':'Printed table and equation arithmetic only; no physical rerun', 'heavy':{'Si12_NT6_over_SiSiO2_PSL':53/.92,'Si12_NT6_over_bareSiO2_PSL':53/2.9,'Si12_NT6_over_rotated06_PSL':53/.73,'Si12_NT6_over_rotated12_PSL':53/.82,'Si9_grating06_over_pillar06':9/7.7,'printed_peak_ratios':[1.1/.18,.35/.11,1.4/.16],'Si74_4_over_A28_MeVu':74.4/28,'C40_over_A12_MeVu':40/12,'pond_temperature_a10_MeV':.51099895*(math.sqrt(1+100/2)-1),'fade_to30min':{str(t):F(30)/F(t) for t in [5,10,20]},'printed_Lx_um':18,'coordinate_range_length_um':21-(-1),'figure9_calibration_labels_MeV':[.60,.97,1.43,2.08]},'liquid':{'thickness_relative_std':.057/3.17,'LDV_relative_std':.268/6.450,'beam_power_W_at_10MeV_10mA':100000,'deposited_fraction':41827/100000,'peak_T_K_from_fig15':293+394.6,'prototype_heat_exchanger_W':16000,'fig15_heat_to_exchanger_rating':41827/16000,'velocity_expected_m_s':2*6.67,'geometry_ratio_fig4':12/3,'temperature_colourbar_fig13_K_approx':[293,344]}}
Path(__file__).with_name('static_arithmetic.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(d))
