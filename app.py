# app.py - Sistema Spese Personali
# Programma a console per gestire categorie, spese e budget mensili.
# Basta lanciare questo file: il database si crea da solo se non c'è.

import sqlite3   # libreria per usare il database SQLite

# ---------------------------------------------------------------
# PREPARAZIONE DEL DATABASE
# ---------------------------------------------------------------

conn = sqlite3.connect("spese.db")        # apre il database (se non c'è lo crea)
conn.execute("PRAGMA foreign_keys = ON")  # attiva i controlli delle FOREIGN KEY
cur = conn.cursor()                       # il cursore serve per fare domande al database

# Creo le tabelle leggendo il file schema.sql (se esistono già non cambia nulla)
with open("schema.sql", "r", encoding="utf-8") as f:
    script = f.read()
conn.executescript(script)

# Se non c'è nessuna categoria, il database è vuoto: carico i dati di esempio
cur.execute("SELECT id FROM Categoria")
if cur.fetchone() is None:
    with open("dati.sql", "r", encoding="utf-8") as f:
        dati = f.read()
    conn.executescript(dati)

# ---------------------------------------------------------------
# MENU PRINCIPALE
# ---------------------------------------------------------------

while True:   # il menu si ripete finché l'utente non sceglie 5
    print()
    print("-------------------------")
    print(" SISTEMA SPESE PERSONALI")
    print("-------------------------")
    print("1. Gestione Categorie")
    print("2. Inserisci Spesa")
    print("3. Definisci Budget Mensile")
    print("4. Visualizza Report")
    print("5. Esci")
    print("-------------------------")

    scelta = input("Inserisci la tua scelta: ")

    match scelta:

        # 1 - Gestione categorie: aggiungo una categoria nuova
        case "1":
            nome = input("Nome della categoria: ")
            if nome == "":
                print("Errore: il nome non può essere vuoto.")
            else:
                # Controllo se la categoria esiste già
                cur.execute("SELECT id FROM Categoria WHERE nome = ?", (nome,))
                trovata = cur.fetchone()
                if trovata is not None:
                    print("La categoria esiste già.")
                else:
                    cur.execute("INSERT INTO Categoria (nome) VALUES (?)", (nome,))
                    conn.commit()   # salva la modifica nel database
                    print("Categoria inserita correttamente.")

        # 2 - Inserisci spesa
        case "2":
            data = input("Data (YYYY-MM-DD): ")
            # float trasforma il testo in numero; se non è un numero metto 0, che sarà segnalato come errore
            try:
                importo = float(input("Importo: "))
            except ValueError:
                importo = 0
            nome_categoria = input("Nome della categoria: ")
            descrizione = input("Descrizione (facoltativa): ")

            if importo <= 0:
                print("Errore: l'importo deve essere un numero maggiore di zero.")
            else:
                # La categoria deve esistere: mi serve il suo id
                cur.execute("SELECT id FROM Categoria WHERE nome = ?", (nome_categoria,))
                riga = cur.fetchone()
                if riga is None:
                    print("Errore: la categoria non esiste.")
                else:
                    id_categoria = riga[0]
                    cur.execute("INSERT INTO Spesa (data, importo, descrizione, categoria) VALUES (?, ?, ?, ?)", (data, importo, descrizione, id_categoria))
                    conn.commit()
                    print("Spesa inserita correttamente.")

        # 3 - Definisci budget mensile (lo inserisce, oppure lo aggiorna se c'è già)
        case "3":
            mese = input("Mese (YYYY-MM): ")
            nome_categoria = input("Nome della categoria: ")
            # come per l'importo: se non è un numero metto 0, che sarà segnalato come errore
            try:
                budget = float(input("Budget: "))
            except ValueError:
                budget = 0

            if budget <= 0:
                print("Errore: il budget deve essere un numero maggiore di zero.")
            else:
                cur.execute("SELECT id FROM Categoria WHERE nome = ?", (nome_categoria,))
                riga = cur.fetchone()
                if riga is None:
                    print("Errore: la categoria non esiste.")
                else:
                    id_categoria = riga[0]
                    # Controllo se esiste già un budget per questo mese e questa categoria
                    cur.execute("SELECT id FROM Budget WHERE mese = ? AND categoria = ?", (mese, id_categoria))
                    esistente = cur.fetchone()
                    if esistente is None:
                        cur.execute("INSERT INTO Budget (mese, importo, categoria) VALUES (?, ?, ?)", (mese, budget, id_categoria))
                    else:
                        cur.execute("UPDATE Budget SET importo = ? WHERE id = ?", (budget, esistente[0]))
                    conn.commit()
                    print("Budget mensile salvato correttamente.")

        # 4 - Report: un secondo menu dentro il primo
        case "4":
            while True:   # questo ciclo si ripete finché non scelgo 4 (torna indietro)
                print()
                print("-------------------------")
                print(" MENU REPORT")
                print("-------------------------")
                print("1. Totale spese per categoria")
                print("2. Spese mensili vs budget")
                print("3. Elenco completo delle spese ordinate per data")
                print("4. Ritorna al menu principale")
                print("-------------------------")

                scelta_report = input("Inserisci la tua scelta: ")

                match scelta_report:

                    # Report 1: totale speso per ogni categoria
                    case "1":
                        cur.execute("""
                            SELECT Categoria.nome, ROUND(SUM(Spesa.importo), 2)
                            FROM Spesa, Categoria
                            WHERE Spesa.categoria = Categoria.id
                            GROUP BY Categoria.nome;
                        """)
                        print()
                        print("Categoria | Totale speso")
                        for riga in cur.fetchall():
                            print(riga[0], "|", riga[1])

                    # Report 2: confronto tra budget e spese del mese
                    case "2":
                        cur.execute("""
                            SELECT SUBSTR(Spesa.data, 1, 7), Categoria.nome, Budget.importo, ROUND(SUM(Spesa.importo), 2)
                            FROM Spesa, Categoria, Budget
                            WHERE Spesa.categoria = Categoria.id
                            AND Budget.categoria = Categoria.id
                            AND Budget.mese = SUBSTR(Spesa.data, 1, 7)
                            GROUP BY Budget.mese, Categoria.nome, Budget.importo
                        """)
                        for riga in cur.fetchall():
                            print()
                            print("Mese:", riga[0])
                            print("Categoria:", riga[1])
                            print("Budget:", riga[2])
                            print("Speso:", riga[3])
                            if riga[3] > riga[2]:
                                print("Stato: SUPERAMENTO BUDGET")
                            else:
                                print("Stato: Budget rispettato")

                    # Report 3: tutte le spese in ordine di data
                    case "3":
                        cur.execute("""
                            SELECT Spesa.data, Categoria.nome, Spesa.importo, Spesa.descrizione
                            FROM Spesa, Categoria
                            WHERE Spesa.categoria = Categoria.id
                            ORDER BY Spesa.data;
                        """)
                        print()
                        print("Data | Categoria | Importo | Descrizione")
                        for riga in cur.fetchall():
                            print(riga[0], "|", riga[1], "|", riga[2], "|", riga[3])

                    # Torno al menu principale (break esce solo da questo ciclo)
                    case "4":
                        break

                    case _:
                        print("Scelta non valida. Riprovare.")

        # 5 - Esci
        case "5":
            print("Arrivederci!")
            break   # esce dal ciclo principale e il programma finisce

        case _:
            print("Scelta non valida. Riprovare.")

# Chiudo il collegamento con il database
conn.close()