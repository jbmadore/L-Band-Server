import time
import sys
from datetime import datetime

HEADER_META = """# TerraRad Tech AG
# PoLRa 3.2
# SN: 10
# FW version: v3.2.3
# timezone: UTC
"""

HEADER_COLS = "Year,Month,Day,Time,UnixTime,uacs,urs,up1,up2,Tir,Tacs,Trs,Taux,Tp1,uacs_std,urs_std,up1_std,up2_std,nsubsamp,t_1s,t_line\n"

# Lignes de base (extrait)
DATA_LINES = [
    "2025 07 09 14:45:58 1752072358.62 964.7829 1022.0832 1001.3994 981.6755 0.00 303.09 303.02 302.71 0.00 0.75 0.72 0.68 0.64 25 16.39 63.08",
    "2025 07 09 14:45:58 1752072358.69 965.2421 1022.0648 1000.9122 981.8148 0.00 303.09 303.02 302.71 0.00 1.05 0.94 1.00 0.53 25 16.06 62.47",
    "2025 07 09 14:45:58 1752072358.75 965.0591 1022.3160 1001.2683 981.3204 0.00 303.09 303.02 302.71 0.00 0.90 0.98 1.08 0.90 25 16.09 62.80",
]

def main():
    if len(sys.argv) < 2:
        print("Usage: python fake_bandl.py <outfile>")
        sys.exit(1)

    outfile = sys.argv[1]

    with open(outfile, "w") as f:
        # écrire entête
        f.write(HEADER_META)
        f.write(HEADER_COLS)
        f.flush()

        i = 0
        while True:
            line = DATA_LINES[i % len(DATA_LINES)]
            now = datetime.utcnow()
            unix = time.time()
            parts = line.split()
            parts[0:4] = [str(now.year), f"{now.month:02d}", f"{now.day:02d}", now.strftime("%H:%M:%S")]
            parts[4] = f"{unix:.2f}"
            new_line = " ".join(parts) + "\n"

            f.write(new_line)
            f.flush()
            print("Wrote:", new_line.strip())

            i += 1
            time.sleep(1)

if __name__ == "__main__":
    main()
