class Config:
    DATABASE = os.path.join(
        os.path.abspath(os.path.dirname(__file__)),
        "..", # On cherche notre dossier instance
        "db.sqlite" # On cherche notre fichier sqlite
    )index . run (debug=True)
    