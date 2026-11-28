-- Report 3: elenco completo delle spese ordinate per data
SELECT Spesa.data, Categoria.nome, Spesa.importo, Spesa.descrizione
FROM Spesa, Categoria
WHERE Spesa.categoria = Categoria.id
ORDER BY Spesa.data;

-- Report 1: totale spese raggruppate per categoria
SELECT Categoria.nome, ROUND(SUM(Spesa.importo), 2)      
FROM Spesa, Categoria
WHERE Spesa.categoria = Categoria.id
GROUP BY Categoria.nome;