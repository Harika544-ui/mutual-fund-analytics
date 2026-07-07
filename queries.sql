SELECT scheme_name, Average_AUM_Cr
FROM mutual_funds
ORDER BY Average_AUM_Cr DESC
LIMIT 5;

SELECT AMC, COUNT(*)
FROM mutual_funds
GROUP BY AMC;

SELECT Scheme_Type, COUNT(*)
FROM mutual_funds
GROUP BY Scheme_Type;

SELECT Scheme_Category, COUNT(*)
FROM mutual_funds
GROUP BY Scheme_Category;

SELECT AVG(NAV)
FROM mutual_funds;

SELECT MAX(NAV)
FROM mutual_funds;

SELECT MIN(NAV)
FROM mutual_funds;

SELECT COUNT(DISTINCT AMC)
FROM mutual_funds;

SELECT COUNT(DISTINCT Scheme_Code)
FROM mutual_funds;

SELECT *
FROM mutual_funds
LIMIT 10;