# Gestione spese personali

Progetto finale di Fondamenti di Informatica.

È un programma da console, scritto in Python, che serve a registrare le proprie spese, dividerle per categoria e controllare il budget di ogni mese. I dati sono salvati in un database SQLite.

## da installare s enon presenti per avvio

- Python 3.10 o più recente (nel codice uso `match`)
- non c'è niente da installare: la libreria `sqlite3` è già dentro Python
- non serve compilare niente

## Come si avvia

Aprire il terminale nella cartella del progetto e scrivere:

python app.py

Se non funziona, provare con `python3 app.py`.

La prima volta il programma crea da solo il file "spese.db" ed usa "schema.sql" per fare le tabelle e "dati.sql" per metterci qualche dato di esempio. Per ricominciare da zero basta cancellare "spese.db".
Ho pensato di inserire un'altra istruzione dal menù per cancellare il db in un attimo, ma ho preferito attenermi alla traccia

## Il menu è composto da:

1. Gestione Categorie: aggiunge una categoria nuova (per esempio Alimentari)
2. Inserisci Spesa: salva una spesa con data, importo, categoria e descrizione (la descrizione si può lasciare vuota)
3. Definisci Budget Mensile: imposta il limite di spesa di una categoria per un mese, e se c'è già lo aggiorna
4. Visualizza Report: apre un secondo menu con tre report (totale per categoria, spese contro budget, elenco di tutte le spese)
5. Esci

## File del progetto

- app.py: il programma
- schema.sql: crea le tabelle
- dati.sql: dati di esempio
- report.sql: le query dei tre report
- demo.mp4: video che mostra il programma in funzione

## Database

Ci sono tre tabelle: Categoria, Spesa e Budget. Spesa e Budget sono collegate a Categoria con una chiave esterna. Negli script SQL ci sono PRIMARY KEY, FOREIGN KEY, CHECK, UNIQUE e NOT NULL.