-- Exercice 3 : lire, rechercher et trier
SELECT * FROM cartes;                                    -- 1. tous les jeux
SELECT nom FROM cartes;                                  -- 2. uniquement les titres
SELECT nom, annee FROM cartes;                           -- 3. titres et années
SELECT * FROM cartes WHERE annee > 2020;                 -- 4. sortis après 2020
SELECT * FROM cartes WHERE rarete = 'ultra-rare';        -- 5. un "genre" (la rareté)
SELECT * FROM cartes WHERE attaque >= 2500;              -- 6. note >= 90 (ici : attaque) 
SELECT * FROM cartes ORDER BY attaque DESC;              -- 7. du mieux noté au moins bien noté
SELECT * FROM cartes ORDER BY attaque DESC LIMIT 3;      -- 8. les trois mieux notés

-- Exercice 4 (bonus)
SELECT * FROM cartes WHERE rarete = 'ultra-rare' AND annee > 2015;
SELECT * FROM cartes WHERE attaque >= 2000 AND statut = 'Terminé'; 
SELECT * FROM cartes WHERE annee BETWEEN 2010 AND 2020;
SELECT * FROM cartes ORDER BY annee DESC;

-- Exercice 5 : UPDATE et DELETE (toujours vérifier le WHERE avant !)
SELECT * FROM cartes WHERE id = 2;
UPDATE cartes SET attaque = 1800 WHERE id = 2;
SELECT * FROM cartes WHERE id = 6;
DELETE FROM cartes WHERE id = 6;

-- Exercice 10 : Top 5
SELECT * FROM cartes WHERE utilisateur_id = 1 ORDER BY attaque DESC LIMIT 5;

-- Exercice 11 : jointure
SELECT cartes.nom, cartes.annee, utilisateurs.pseudo
FROM cartes
JOIN utilisateurs ON cartes.utilisateur_id = utilisateurs.id;
