"""Inspect the eight Zenodo 22877499 namelists without executing them.

python check_zenodo.py DIRECTORY
DIRECTORY contains downloaded .py files or .py.txt copies and z.json
from https://zenodo.org/api/records/22877499 .
"""
import ast
import hashlib
import json
from pathlib import Path
import re
import sys

root = Path(sys.argv[1])
record = json.loads((root / 'z.json').read_text())
assert record['id'] == 22877499 and len(record['files']) == 8
rows = []
for item in sorted(record['files'], key=lambda x: x['key']):
    key = item['key']
    assert re.fullmatch(r'(droplet1x22|droplet025x86|gas)i7(I10|I100)?\.py', key)
    src = root / key
    raw = (src if src.exists() else root / (key + '.txt')).read_bytes()
    assert len(raw) == item['size'] and 'md5:' + hashlib.md5(raw).hexdigest() == item['checksum']
    tree = ast.parse(raw)
    vals = {n.targets[0].id: ast.unparse(n.value) for n in tree.body
            if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)}
    calls = [n.value for n in tree.body if isinstance(n, ast.Expr) and isinstance(n.value, ast.Call)]
    fields = {ast.unparse(n.func): {arg.arg:ast.unparse(arg.value) for arg in n.keywords}
              for n in calls}
    assert fields['Species']['name'] == "'xenon'"
    assert fields['Species']['charge'] == '7.0'
    assert fields['Collisions']['ionizing'] == 'True'
    assert fields['Main']['geometry'] == "'2Dcartesian'"
    assert float(fields['Main']['reference_angular_frequency_SI']) == 2.356125e15
    row = dict(file=key, url=item['links']['self'], bytes=len(raw),
               md5_verified=item['checksum'], sha256=hashlib.sha256(raw).hexdigest(),
               geometry='2Dcartesian', charge=7, ionizing_collisions=True,
               field_model=fields['Species']['ionization_model'],
               a0=fields['LaserGaussian2D']['a0'],
               scalars={k:vals[k] for k in ('ne','resx','resy','nppc','Lsimx','Lsimy','FWHMinI','FWHMtinI')})
    if key.startswith('droplet'):
        radii = []
        for f in tree.body:
            if isinstance(f, ast.FunctionDef) and f.name in ('ndens','ndensXe','ppc','ppcXe'):
                for test in ast.walk(f):
                    if isinstance(test, ast.Compare) and isinstance(test.ops[0], ast.Lt):
                        rhs = ast.unparse(test.comparators[0])
                        r = float(re.fullmatch(r'\(([0-9.]+) \* l0\) \*\* 2', rhs)[1])
                        radii.append([f.name, test.lineno, r])
        assert len(radii)==8 and len({x[2] for x in radii}) == 1
        row.update(radius_tests_function_line_lambda=radii, diameter_nm=2 * radii[0][2] * 800)
    rows.append(row)
print(json.dumps(dict(doi=record['doi'],method='Static AST checks only. 800 nm per wavelength. No run provenance or diagnostics in deposit.',files=rows),indent=2))
