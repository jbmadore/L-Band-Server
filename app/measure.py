import pandas as pd
import time

def parse_bandl_file(filepath: str):
    meta = {}
    header = None
    data_lines = []

    with open(filepath, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith("#"):
                # En-tête textuelle (métadonnées)
                if ":" in line:
                    keyval = line.lstrip("#").strip()
                    if ":" in keyval:
                        key, val = keyval.split(":", 1)
                        meta[key.strip()] = val.strip()
                continue
            if header is None:
                # ligne de colonnes, séparée par des virgules
                header = [h.strip() for h in line.split(",")]
            else:
                # lignes de données → séparateur = espaces
                data_lines.append(line.split())

    if header is None:
        raise ValueError("Header non trouvé dans le fichier")

    # Construire DataFrame
    df = pd.DataFrame(data_lines, columns=header)

    # Conversion numérique
    for col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="ignore")

    # Retourner meta + colonnes importantes
    return {
        "meta": meta,
        "data": df[["Year", "Month", "Day", "Time", "up1", "up2"]]
    }


# def follow_bandl_file(filepath: str):
#     """Génère les nouvelles lignes ajoutées à un fichier .dat en continu."""
#     with open(filepath, "r") as f:
#         # Sauter les commentaires + header
#         for line in f:
#             if not line.startswith("#"):
#                 if "," in line:  # header
#                     header = [h.strip() for h in line.split(",")]
#                     up1_idx = header.index("up1")
#                     up2_idx = header.index("up2")
#                     time_idx = header.index("Time")
#                 break

#         # Boucle de suivi
#         while True:
#             pos = f.tell()
#             line = f.readline()
#             if not line:  # pas de nouvelle ligne → attendre
#                 time.sleep(0.2)
#                 f.seek(pos)
#                 print('no new lines')
#             else:
#                 parts = line.strip().split()
#                 if len(parts) <= max(up1_idx, up2_idx):
#                     continue
#                 yield {
#                     "time": parts[time_idx],
#                     "up1": float(parts[up1_idx]),
#                     "up2": float(parts[up2_idx]),
#                 }
#                 print("STREAM:", {"time": parts[time_idx], "up1": parts[up1_idx], "up2": parts[up2_idx]})

# def follow_bandl_file(filepath: str):
#     """Génère les nouvelles lignes ajoutées à un fichier .dat en continu."""
#     with open(filepath, "r") as f:
#         # Sauter les commentaires + header
#         while True:
#             line = f.readline()
#             if not line:
#                 raise ValueError("Header non trouvé dans le fichier")
#             if not line.startswith("#"):
#                 if "," in line:  # header
#                     header = [h.strip() for h in line.split(",")]
#                     up1_idx = header.index("up1")
#                     up2_idx = header.index("up2")
#                     time_idx = header.index("Time")
#                 break

#         # Boucle de suivi
#         while True:
#             pos = f.tell()
#             line = f.readline()
#             if not line:  # pas de nouvelle ligne → attendre
#                 time.sleep(0.2)
#                 f.seek(pos)
#                 print("no new lines")
#             else:
#                 parts = line.strip().split()
#                 if len(parts) <= max(up1_idx, up2_idx):
#                     continue
#                 row = {
#                     "time": parts[time_idx],
#                     "up1": float(parts[up1_idx]),
#                     "up2": float(parts[up2_idx]),
#                 }
#                 print("STREAM:", row)
#                 yield row

def follow_bandl_file(filepath: str):
    """Suis le fichier .dat et yield seulement les nouvelles lignes."""
    with open(filepath, "r") as f:
        # Sauter l'entête et le header
        while True:
            line = f.readline()
            if not line:
                raise ValueError("Header non trouvé dans le fichier")
            if not line.startswith("#"):
                if "," in line:
                    header = [h.strip() for h in line.split(",")]
                    up1_idx = header.index("up1")
                    up2_idx = header.index("up2")
                    time_idx = header.index("Time")
                break

        # Se placer à la fin pour ne lire que le "live"
        f.seek(0, 2)

        # Boucle de suivi → lit uniquement les nouvelles lignes
        while True:
            line = f.readline()
            if not line:
                time.sleep(0.2)
                continue

            parts = line.strip().split()
            if len(parts) <= max(up1_idx, up2_idx):
                continue

            yield {
                "time": parts[time_idx],
                "up1": float(parts[up1_idx]),
                "up2": float(parts[up2_idx]),
            }
