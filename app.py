import sqlite3
from flask import Flask, render_template, jsonify, request
from config import Config

monSite = Flask(__name__)

# "Flask, prends toutes les variables de la classe Config"
monSite.config.from_object(Config)


# Connexion à la DB SQLite
def get_db():
    db = sqlite3.connect(monSite.config["DATABASE"])
    db.row_factory = sqlite3.Row  # une ligne se lit comme un dictionnaire
    db.execute("PRAGMA foreign_keys = ON")
    return db


# Page Principale
@monSite.route("/")
def homePage():
    return render_template("index.html")


# Exercices 6 et 9 : lire les cartes (avec filtres)
@monSite.route("/api/cartes")
# Exercices 6, 9 et 11 : lire les cartes (filtres + propriétaire avec JOIN)
@monSite.route("/api/cartes")
def get_cartes():
    requete = """
        SELECT cartes.*, utilisateurs.pseudo
        FROM cartes
        JOIN utilisateurs ON cartes.utilisateur_id = utilisateurs.id
        WHERE 1=1
    """
    valeurs = []

    # Bibliothèque d'un utilisateur précis
    if request.args.get("utilisateur_id"):
        requete += " AND cartes.utilisateur_id = ?"
        valeurs.append(request.args["utilisateur_id"])

    # Recherche par titre
    if request.args.get("q"):
        requete += " AND cartes.nom LIKE ?"
        valeurs.append("%" + request.args["q"] + "%")

    # Filtre par "genre" (la rareté)
    if request.args.get("rarete"):
        requete += " AND cartes.rarete = ?"
        valeurs.append(request.args["rarete"])

    # Filtre par année
    if request.args.get("annee"):
        requete += " AND cartes.annee = ?"
        valeurs.append(request.args["annee"])

    # Filtre par note minimale (ici : l'attaque)
    if request.args.get("note_min"):
        requete += " AND cartes.attaque >= ?"
        valeurs.append(request.args["note_min"])

    requete += " ORDER BY cartes.id"

    db = get_db()
    curseur = db.cursor()

    curseur.execute(requete, valeurs)
    cartes = curseur.fetchall()

    db.close()
    return jsonify([dict(carte) for carte in cartes])
    return jsonify([dict(carte) for carte in cartes])
def valider(data):
    if not data:
        return None, "JSON manquant"

    nom = (data.get("nom") or "").strip()
    if not nom:
        return None, "Le nom est obligatoire"

    if data.get("rarete") not in ["rare", "super-rare", "epic", "ultra-rare", "legendary"]:
        return None, "Rareté invalide"

    statut = data.get("statut") or "En cours"
    if statut not in ["A faire", "En cours", "Terminé"]:
        return None, "Statut invalide"

    try:
        attaque = int(data.get("attaque"))
        defense = int(data.get("defense"))
        annee = int(data["annee"]) if data.get("annee") not in (None, "") else None
    except (TypeError, ValueError):
        return None, "Attaque, défense et année doivent être des nombres"

    return {
        "nom": nom,
        "annee": annee,
        "rarete": data["rarete"],
        "type_carte": data.get("type_carte", ""),
        "niveau": data.get("niveau", ""),
        "attaque": attaque,
        "defense": defense,
        "effet": data.get("effet", ""),
        "statut": statut,
        "image": data.get("image") or ""
    }, None


# Exercice 7 : ajouter une carte
@monSite.route("/api/cartes", methods=["POST"])
def add_carte():
    data = request.get_json(silent=True)
    carte, erreur = valider(data)

    if erreur:
        return jsonify({"error": erreur}), 400

    try:
        utilisateur_id = int(data.get("utilisateur_id"))
    except (TypeError, ValueError):
        return jsonify({"error": "utilisateur_id manquant"}), 400

    db = get_db()
    curseur = db.cursor()

    curseur.execute("SELECT 1 FROM utilisateurs WHERE id = ?", (utilisateur_id,))
    if not curseur.fetchone():
        db.close()
        return jsonify({"error": "Utilisateur introuvable"}), 404

    curseur.execute("""
        INSERT INTO cartes (
            nom, annee, rarete, type_carte, niveau, attaque, defense,
            effet, statut, image, utilisateur_id
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        carte["nom"], carte["annee"], carte["rarete"], carte["type_carte"],
        carte["niveau"], carte["attaque"], carte["defense"], carte["effet"],
        carte["statut"], carte["image"], utilisateur_id
    ))

    db.commit()
    nouvel_id = curseur.lastrowid
    db.close()

    return jsonify({"message": "Carte ajoutée", "id": nouvel_id}), 201
    # Vérifie les données reçues (utilisé par POST et PUT)
def valider(data):
    if not data:
        return None, "JSON manquant"

    nom = (data.get("nom") or "").strip()
    if not nom:
        return None, "Le nom est obligatoire"

    if data.get("rarete") not in ["rare", "super-rare", "epic", "ultra-rare", "legendary"]:
        return None, "Rareté invalide"

    statut = data.get("statut") or "En cours"
    if statut not in ["A faire", "En cours", "Terminé"]:
        return None, "Statut invalide"

    try:
        attaque = int(data.get("attaque"))
        defense = int(data.get("defense"))
        annee = int(data["annee"]) if data.get("annee") not in (None, "") else None
    except (TypeError, ValueError):
        return None, "Attaque, défense et année doivent être des nombres"

    return {
        "nom": nom,
        "annee": annee,
        "rarete": data["rarete"],
        "type_carte": data.get("type_carte", ""),
        "niveau": data.get("niveau", ""),
        "attaque": attaque,
        "defense": defense,
        "effet": data.get("effet", ""),
        "statut": statut,
        "image": data.get("image") or ""
    }, None


# Exercice 7 : ajouter une carte
@monSite.route("/api/cartes", methods=["POST"])
def add_carte():
    data = request.get_json(silent=True)
    carte, erreur = valider(data)

    if erreur:
        return jsonify({"error": erreur}), 400

    try:
        utilisateur_id = int(data.get("utilisateur_id"))
    except (TypeError, ValueError):
        return jsonify({"error": "utilisateur_id manquant"}), 400

    db = get_db()
    curseur = db.cursor()

    curseur.execute("SELECT 1 FROM utilisateurs WHERE id = ?", (utilisateur_id,))
    if not curseur.fetchone():
        db.close()
        return jsonify({"error": "Utilisateur introuvable"}), 404

    curseur.execute("""
        INSERT INTO cartes (
            nom, annee, rarete, type_carte, niveau, attaque, defense,
            effet, statut, image, utilisateur_id
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        carte["nom"], carte["annee"], carte["rarete"], carte["type_carte"],
        carte["niveau"], carte["attaque"], carte["defense"], carte["effet"],
        carte["statut"], carte["image"], utilisateur_id
    ))

    db.commit()
    nouvel_id = curseur.lastrowid
    db.close()

    return jsonify({"message": "Carte ajoutée", "id": nouvel_id}), 201
    db = get_db()
    curseur = db.cursor()

    curseur.execute("SELECT * FROM cartes ORDER BY id")
    cartes = curseur.fetchall()

    db.close()
    return jsonify([dict(carte) for carte in cartes])
    # Exercice 8 : modifier une carte
@monSite.route("/api/cartes/<int:carte_id>", methods=["PUT"])
def update_carte(carte_id):
    data = request.get_json(silent=True)
    carte, erreur = valider(data)

    if erreur:
        return jsonify({"error": erreur}), 400

    db = get_db()
    curseur = db.cursor()

    curseur.execute("""
        UPDATE cartes
        SET nom = ?, annee = ?, rarete = ?, type_carte = ?, niveau = ?,
            attaque = ?, defense = ?, effet = ?, statut = ?, image = ?
        WHERE id = ?
    """, (
        carte["nom"], carte["annee"], carte["rarete"], carte["type_carte"],
        carte["niveau"], carte["attaque"], carte["defense"], carte["effet"],
        carte["statut"], carte["image"], carte_id
    ))

    db.commit()
    lignes_modifiees = curseur.rowcount
    db.close()

    if lignes_modifiees == 0:
        return jsonify({"error": "Carte introuvable"}), 404

    return jsonify({"message": "Carte modifiée"})


# Exercice 8 : supprimer une carte
@monSite.route("/api/cartes/<int:carte_id>", methods=["DELETE"])
def delete_carte(carte_id):
    db = get_db()
    curseur = db.cursor()

    curseur.execute("DELETE FROM cartes WHERE id = ?", (carte_id,))

    db.commit()
    lignes_supprimees = curseur.rowcount
    db.close()

    if lignes_supprimees == 0:
        return jsonify({"error": "Carte introuvable"}), 404

    return jsonify({"message": "Carte supprimée"})
# Exercice 10 : le Top 5 (les 5 cartes avec la meilleure attaque)
@monSite.route("/api/top5")
def get_top5():
    requete = "SELECT * FROM cartes"
    valeurs = []

    if request.args.get("utilisateur_id"):
        requete += " WHERE utilisateur_id = ?"
        valeurs.append(request.args["utilisateur_id"])

    requete += " ORDER BY attaque DESC LIMIT 5"

    db = get_db()
    curseur = db.cursor()

    curseur.execute(requete, valeurs)
    cartes = curseur.fetchall()

    db.close()
    return jsonify([dict(carte) for carte in cartes])


# Exercice 10 : la page "Mon Top 5"
@monSite.route("/top5")
def top5Page():
    return render_template("top5.html")
# Exercice 11 : la liste des utilisateurs
@monSite.route("/api/utilisateurs")
def get_utilisateurs():
    db = get_db()
    curseur = db.cursor()

    curseur.execute("SELECT id, pseudo FROM utilisateurs ORDER BY id")
    utilisateurs = curseur.fetchall()

    db.close()
    return jsonify([dict(utilisateur) for utilisateur in utilisateurs])
if __name__ == "__main__":
    monSite.run(debug=True)
