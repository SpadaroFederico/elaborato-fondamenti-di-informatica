-- tabella categoria utile per determinare i tipi di spesa
CREATE TABLE IF NOT EXISTS Categoria (
    id    INTEGER PRIMARY KEY,              --id univoco
    nome  VARCHAR(30) NOT NULL UNIQUE       --nome necessariamente non nullo e unico
);

CREATE TABLE IF NOT EXISTS Spesa (
    id           INTEGER PRIMARY KEY,
    data         DATE NOT NULL,                                 --data non nulla
    importo      DECIMAL(8,2) CHECK (importo > 0) NOT NULL,     --importo (fino a 999.999,99) necessariamente maggiore di 0 e non nullo
    descrizione  VARCHAR(300),                                  -- descrizione fino a 300 caratteri
    categoria    INTEGER NOT NULL,                              -- id della categoria, non nullo
    FOREIGN KEY (categoria) REFERENCES Categoria (id)           -- reference alla tabella categoria tramite id univoco
);

CREATE TABLE IF NOT EXISTS Budget (
    id         INTEGER PRIMARY KEY,
    mese       VARCHAR(7) NOT NULL,      -- dovendo specificare il mese (YYYY-MM) e non data completa utilizzo VARCHAR 
    importo    DECIMAL(8,2) CHECK (importo > 0) NOT NULL,   -- budget (fino a 999.999,99) sempre maggiore di 0 mai nullo 
    categoria  INTEGER NOT NULL,                            -- id della categoria, mai nullo
    UNIQUE (mese, categoria),            -- specificata univocità per mese e categoria che non possono ripetersi    
    FOREIGN KEY (categoria) REFERENCES Categoria (id)       -- reference alla categoria tramite id univoco
);