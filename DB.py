import sqlite3
from config import Config


def creer_base_et_table():
    connexion = None
    curseur = None

    try:
        with open(Config.SCHEMA, encoding="utf-8") as fichier:
            script = fichier.read()

        connexion = sqlite3.connect(Config.DATABASE)

        # Exécute tout schema.sql : CREATE TABLE + INSERT INTO
        connexion.executescript(script)
        connexion.commit()

        curseur = connexion.cursor()
        curseur.execute("""
            SELECT cartes.nom, cartes.rarete, cartes.attaque, utilisateurs.pseudo
            FROM cartes
            JOIN utilisateurs ON cartes.utilisateur_id = utilisateurs.id
            ORDER BY cartes.attaque DESC
        """)

        for carte in curseur.fetchall():
            print(carte)

        print("Base créée :", Config.DATABASE)

    except sqlite3.Error as erreur:
        print(f"Erreur SQLite : {erreur}")

        if connexion:
            connexion.rollback()

    finally:
        if curseur:
            curseur.close()

        if connexion:
            connexion.close()


if __name__ == "__main__":
    creer_base_et_table()
