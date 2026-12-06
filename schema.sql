-- Exercice 1 : créer les tables
DROP TABLE IF EXISTS cartes;
DROP TABLE IF EXISTS utilisateurs;

CREATE TABLE utilisateurs (
    id INTEGER PRIMARY KEY,
    pseudo VARCHAR(50) NOT NULL
);

CREATE TABLE cartes (
    id INTEGER PRIMARY KEY,
    nom VARCHAR(200) NOT NULL,
    annee INT,                            -- année de sortie de la carte
    rarete VARCHAR(30) NOT NULL,          -- rare, super-rare, epic, ultra-rare, legendary
    type_carte VARCHAR(100),
    niveau VARCHAR(100),
    attaque INT NOT NULL,                 -- sert de "note" pour le Top 5
    defense INT NOT NULL,
    effet TEXT,
    statut VARCHAR(30) DEFAULT 'En cours',  -- A faire, En cours, Terminé
    image VARCHAR(200),
    utilisateur_id INTEGER NOT NULL,
    FOREIGN KEY (utilisateur_id) REFERENCES utilisateurs(id)
);

-- Exercice 2 : ajouter des données
INSERT INTO utilisateurs (pseudo) VALUES ('Chef'), ('Camarade');

INSERT INTO cartes (nom, annee, rarete, type_carte, niveau, attaque, defense, effet, statut, image, utilisateur_id) VALUES
('M. Mega Magicien du turfu !!!', 2024, 'ultra-rare', 'Magie', 'Arbitre De Guerres', 2500, 1900, 'gagne la partie instant sans pré-avis d''adversaire.', 'Terminé', 'assets/magicieng.jpg', 1),
('La Porte', 2021, 'epic', 'Mur', 'Mur D''Acier', 1600, 2000, 'ce monstre a un business de Porte En Porte.', 'En cours', 'assets/la_porte.webp', 1),
('Lézard bleu aux yeux blanc', 2023, 'ultra-rare', 'Aérien', 'Plus fort que Claude', 3000, 2500, 'tu dois sacrifier ta capacité de Lire (et d''utiliser Claude par la même occasion).', 'Terminé', 'assets/lezard.jpg', 1),
('La super truite de la mort qui tue', 2025, 'legendary', 'Monarchie', 'Renne', 3500, 900, 'elle te regarde, tu meurs.', 'En cours', 'assets/truite.jpeg', 1),
('Bombe atomique', 2019, 'ultra-rare', 'TsarBomba', 'Rusisa Win', 2600, 1000, 'ce monstre fait boom quand on le regarde mal ou que l''on utilise Claude.', 'A faire', 'assets/boom.jpg', 1),
('Carte du camarade', 2022, 'rare', 'Mur', 'Débutant', 1200, 800, 'exemple pour tester la bibliothèque d''un autre utilisateur.', 'En cours', 'assets/la_porte.webp', 2);