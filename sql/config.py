import os


class Config:
    # Fichier SQLite : <dossier du projet>/sql/db.sqlite
    DATABASE = os.path.join(
        os.path.abspath(os.path.dirname(__file__)),
        "sql",
        "db.sqlite"
    )
    # Fichier SQL qui crée les tables et insère les cartes
    SCHEMA = os.path.join(
        os.path.abspath(os.path.dirname(__file__)),
        "sql",
        "schema.sql"
    )
