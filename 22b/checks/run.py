"""Compile and run the independent verifier on the pinned data."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import os
source = Path(__file__).resolve().parent
data = (source/'certificate.json').read_bytes()
if hashlib.sha256(data).hexdigest() != 'e84c49a58f16a586849219fb86ee264249768eb7b94c2390deec44b3e23fa75c':
    raise ValueError("wrong coefficient file")
table = json.loads(data)
terms = []
for strand in ('Out','In'):
    for letter in ('a','b','t'):
        values = table[letter + strand + '_nums']
        if len(values) != 18 + (letter == 'a') or any(type(x) is not int for x in values):
            raise ValueError("bad row")
        terms += values
with tempfile.TemporaryDirectory(dir=source) as w:
    compiler = os.environ.get('CXX','c++')
    subprocess.run([compiler, '-std=c++20', '-O2', '-fno-fast-math', '-Wall',
                    str(source/'review.cpp'),'-o',w+'/test'],check=True,timeout=int(os.environ.get('CXX_TIMEOUT',25)))
    inputs = ' '.join(map(str,terms))+'\n'
    timeout = int(os.environ.get('RUN_TIMEOUT',55))
    subprocess.run([w+'/test'],input=inputs,text=True,check=True,timeout=timeout)
    negative = subprocess.run([w+'/test','--negative'],input=inputs,text=True,
                              capture_output=True,timeout=timeout)
    words = negative.stderr.split()
    if (negative.returncode != 1 or len(words) != 11 or
        words[:7] != ['unresolved','00','1','0','30237','35298','65536'] or
        not 0 < int(words[7]) <= int(words[8]) < 4*2**50 or
        words[-2:] != ['FAIL','separation']):
        raise RuntimeError('negative control did not prove the expected collision\n'
                           +negative.stderr)
    print('PASS. The old unscaled box was rejected. Squared distance upper numerator',words[8])
