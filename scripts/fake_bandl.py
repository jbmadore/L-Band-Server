import time
from datetime import datetime

HEADER_META = """# TerraRad Tech AG
# PoLRa 3.2
# SN: 10
# FW version: v3.2.3
# timezone: UTC
"""

HEADER_COLS = "Year,Month,Day,Time,UnixTime,uacs,urs,up1,up2,Tir,Tacs,Trs,Taux,Tp1,uacs_std,urs_std,up1_std,up2_std,nsubsamp,t_1s,t_line\n"

# Lignes de base (extrait de tes données)
DATA_LINES = [
    "2025 07 09 14:45:58 1752072358.62 964.7829 1022.0832 1001.3994 981.6755 0.00 303.09 303.02 302.71 0.00 0.75 0.72 0.68 0.64 25 16.39 63.08",
    "2025 07 09 14:45:58 1752072358.69 965.2421 1022.0648 1000.9122 981.8148 0.00 303.09 303.02 302.71 0.00 1.05 0.94 1.00 0.53 25 16.06 62.47",
    "2025 07 09 14:45:58 1752072358.75 965.0591 1022.3160 1001.2683 981.3204 0.00 303.09 303.02 302.71 0.00 0.90 0.98 1.08 0.90 25 16.09 62.80",
    "2025 07 09 14:45:58 1752072358.81 964.8520 1022.5048 1001.1924 981.1910 0.00 303.09 303.02 302.71 0.00 1.16 0.93 0.66 1.10 25 16.11 62.84",
    "2025 07 09 14:45:58 1752072358.88 964.7595 1022.5109 1001.2336 980.9704 0.00 303.09 303.02 302.84 0.00 1.03 0.81 0.86 0.94 25 16.10 62.81",
]

OUTFILE = "POLRA3_FAKE.dat"

def main():
    with open(OUTFILE, "w") as f:
        # écrire entête et header
        f.write(HEADER_META)
        f.write(HEADER_COLS)
        f.flush()

        # boucler indéfiniment en réutilisant les DATA_LINES
        i = 0
        while True:
            line = DATA_LINES[i % len(DATA_LINES)]
            # remplacer la date/heure/UnixTime pour simuler du "live"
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
