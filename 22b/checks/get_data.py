"""Download only the published v3 coefficient file. Contains no downloaded code."""
import hashlib
from pathlib import Path
import urllib.request

root = 'https://raw.githubusercontent.com/theslyprofessor/opt-certs-2026-12/2c23ad9e8aaf3cea253842fe8b0950d6d6e2f8d3/C_22b_ub_v3/'
digests = {
    'certificate.json':'e84c49a58f16a586849219fb86ee264249768eb7b94c2390deec44b3e23fa75c'
}
for name, digest in digests.items():
    out = Path(__file__).resolve().with_name(name)
    if out.exists():
        data = out.read_bytes()
    else:
        with urllib.request.urlopen(root+name, timeout=40) as response:
            data = response.read(100000)
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError('Unexpected source digest for '+name)
    if not out.exists():
        with out.open("xb") as file:
            file.write(data)
    print(name, digest)
