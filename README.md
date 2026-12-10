# MegaShop – Data Engineering Pipeline

## Descrizione del progetto

Il progetto consiste nello sviluppo di una pipeline di Data Engineering per una catena di negozi di elettronica denominata MegaShop.

L'obiettivo è generare, elaborare e analizzare un dataset di transazioni commerciali utilizzando diverse tecnologie Python per la gestione e l'elaborazione dei Big Data.

## Tecnologie utilizzate

- **Python** – sviluppo del codice e generazione dei dati.
- **Pandas** – lettura e analisi dei file JSON.
- **Dask** – elaborazione parallela dei dati.
- **PySpark** – elaborazione distribuita e integrazione dei dataset.
- **Spark Structured Streaming** – elaborazione di dati in streaming.
- **Matplotlib e Seaborn** – visualizzazione grafica dei risultati.

## Struttura del progetto

```text
MegaShop_DataEngineering/
│
├── generator.py
├── esercizio_1.py
├── MegaShop_DataEngineering.ipynb
├── fatturato_per_categoria.png
├── README.md
└── .gitignore
```

I dataset vengono generati automaticamente dal programma `generator.py` e salvati nella cartella `data_local`, esclusa dal repository per evitare di caricare file di grandi dimensioni.

## Esercizi sviluppati

### Esercizio 0 – Generazione dei dati

Generazione di un dataset simulato contenente 500.000 transazioni commerciali, suddivise in cinque batch.

Vengono inoltre generate le anagrafiche dei prodotti, dei clienti e delle regioni.

I dati sono salvati in formato Parquet e JSON Lines.

### Esercizio 1 – Elaborazione con Pandas e Dask

- Lettura sequenziale dei file JSON attraverso Pandas.
- Calcolo del fatturato totale per ciascun file e del fatturato complessivo.
- Lettura dei file tramite Dask.
- Calcolo dell'importo medio delle transazioni per tipologia di pagamento.

### Esercizio 2 – Pipeline ETL con PySpark

- Creazione di una SparkSession.
- Caricamento dei dataset Parquet.
- Join tra transazioni, prodotti e regioni.
- Selezione delle variabili richieste.
- Salvataggio del dataset elaborato in formato Parquet, con partizionamento per anno.

### Esercizio 3 – Analisi e visualizzazione

Aggregazione del fatturato totale per categoria di prodotto mediante PySpark.

Conversione dei risultati aggregati in Pandas e realizzazione di un grafico a barre utilizzando Seaborn e Matplotlib.

Il grafico prodotto è disponibile nel file `fatturato_per_categoria.png`.

### Esercizio 4 – Bonus: Structured Streaming

Implementazione di un processo di streaming con Spark Structured Streaming.

Il sistema monitora una cartella contenente nuovi file JSON, acquisisce le transazioni e calcola il numero di operazioni per regione, visualizzando i risultati tramite Console Sink.

## Esecuzione del progetto

### Generazione dei dati ed esercizio 1

Per eseguire la parte locale del progetto è necessario installare Python e le librerie richieste.

Installazione delle dipendenze:

```bash
pip install pandas "dask[dataframe]" pyarrow matplotlib seaborn
```

Generazione dei dataset:

```bash
python generator.py
```

Esecuzione dell'esercizio 1:

```bash
python esercizio_1.py
```

### Esercizi 2, 3 e 4

Gli esercizi basati su PySpark sono stati sviluppati ed eseguiti tramite Google Colab, utilizzando il notebook `MegaShop_DataEngineering.ipynb`.

Il notebook contiene il codice, le elaborazioni e i risultati ottenuti.

Per eseguirlo, è necessario caricare su Colab i dataset generati localmente e installare PySpark nell'ambiente di lavoro.

## Note

I dataset non sono inclusi nel repository perché possono essere rigenerati attraverso `generator.py`.

Il progetto è stato sviluppato a scopo didattico per sperimentare diverse tecnologie di Data Engineering e analisi dei dati.