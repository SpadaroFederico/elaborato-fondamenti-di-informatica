-- Report 1: totale delle spese per categoria
SELECT Categoria.nome, ROUND(SUM(Spesa.importo), 2)
FROM Spesa, Categoria
WHERE Spesa.categoria = Categoria.id
GROUP BY Categoria.nome;

-- Report 2: spese mensili confrontate con il budget
SELECT SUBSTR(Spesa.data, 1, 7), Categoria.nome, Budget.importo, ROUND(SUM(Spesa.importo), 2)
FROM Spesa, Categoria, Budget
WHERE Spesa.categoria = Categoria.id
AND Budget.categoria = Categoria.id
AND Budget.mese = SUBSTR(Spesa.data, 1, 7)
GROUP BY Budget.mese, Categoria.nome, Budget.importo;

-- Report 3: elenco completo delle spese ordinate per data
SELECT Spesa.data, Categoria.nome, Spesa.importo, Spesa.descrizione
FROM Spesa, Categoria
WHERE Spesa.categoria = Categoria.id
ORDER BY Spesa.data;