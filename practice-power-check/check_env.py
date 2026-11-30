"""Pre-competition environment & NASA endpoint readiness check."""

import json
import shutil
import subprocess
import sys
import urllib.request


def main() -> None:
    if sys.version_info < (3, 10):
        raise SystemExit(f"Python >= 3.10 required, found {sys.version}")
    print(f"[OK] Python {sys.version.split()[0]}")

    for tool in ("git", "node"):
        path = shutil.which(tool)
        if not path:
            raise SystemExit(f"[FAIL] Missing required tool: {tool}")
        ver = subprocess.check_output([tool, "--version"], text=True).strip()
        print(f"[OK] {tool}: {ver}")

    power_url = (
        "https://power.larc.nasa.gov/api/temporal/climatology/point"
        "?parameters=T2M,PRECTOTCORR&community=AG&longitude=105.78&latitude=10.03&format=JSON"
    )
    req = urllib.request.Request(power_url, headers={"User-Agent": "Farm with NASA-PrepCheck/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        t2m_ann = data["properties"]["parameter"]["T2M"]["ANN"]
        print(f"[OK] NASA POWER live check passed (Can Tho T2M ANN = {t2m_ann} C)")


if __name__ == "__main__":
    main()
