INSERT INTO Categoria (nome)
VALUES ('Alimentari');

INSERT INTO Categoria (nome)
VALUES ('Trasporti');

INSERT INTO Categoria (nome)
VALUES ('Bollette');

INSERT INTO Categoria (nome)
VALUES ('Affitto');

INSERT INTO Spesa (data, importo, descrizione, categoria)
VALUES ('2026-01-02', 30.57, 'Cena di lavoro', 1);

INSERT INTO Spesa (data, importo, descrizione, categoria)
VALUES ('2026-01-27', 40.89, 'Acquisti al supermercato', 1);

INSERT INTO Spesa (data, importo, descrizione, categoria)
VALUES ('2026-05-12', 15.5, 'Uber', 2);

INSERT INTO Spesa (data, importo, descrizione, categoria)
VALUES ('2026-07-01', 270.60, 'Acqua-Luce-Gas', 3);

INSERT INTO Spesa (data, importo, descrizione, categoria)
VALUES ('2026-10-15', 350.00, 'affitto mensile', 4);

INSERT INTO Budget (mese, importo, categoria)
VALUES ('2026-01', 100.00, 1);

INSERT INTO Budget (mese, importo, categoria)
VALUES ('2026-10', 320.00, 4);
