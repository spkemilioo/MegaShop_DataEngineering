
# ============================================================
# MEGASHOP - ESERCIZIO 1
# Ingestion e limiti di memoria: Pandas vs Dask
# ============================================================

import glob
import os
import pandas as pd
import dask.dataframe as dd


# Percorso della cartella contenente i file JSONL
JSON_DIR = "data_local/json"

# Individuazione di tutti i file JSONL
files = sorted(glob.glob(os.path.join(JSON_DIR, "*.jsonl")))


# Controllo dell'esistenza dei file
if not files:
    raise FileNotFoundError("Nessun file JSONL trovato nella cartella data_local/json")


# ============================================================
# PARTE 1 - ELABORAZIONE CON PANDAS
# ============================================================

print("\n========== PANDAS ==========")

totale_generale = 0

# Lettura dei file uno alla volta
for file in files:

    # Caricamento del singolo file JSONL
    df = pd.read_json(file, lines=True)

    # Calcolo della somma degli importi
    totale_file = df["amount"].sum()

    # Aggiornamento del totale generale
    totale_generale += totale_file

    print(f"File: {os.path.basename(file)}")
    print(f"Totale vendite: {totale_file:.2f} euro")

# Stampa del totale complessivo
print("\nTotale generale delle vendite:")
print(f"{totale_generale:.2f} euro")


# ============================================================
# PARTE 2 - ELABORAZIONE CON DASK
# ============================================================

print("\n========== DASK ==========")

# Lettura simultanea di tutti i file JSONL
ddf = dd.read_json(
    os.path.join(JSON_DIR, "*.jsonl"),
    lines=True,
    dtype={"ts": "object"}
)

# Raggruppamento per tipologia di pagamento
# e calcolo della media degli importi
media_pagamenti = ddf.groupby("payment_type")["amount"].mean()

# Esecuzione effettiva del calcolo
risultato = media_pagamenti.compute()

# Stampa dei risultati
print("\nImporto medio delle vendite per metodo di pagamento:")
print(risultato)
