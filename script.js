const conteneur = document.getElementById("cartes");

const LABELS = {
    "rare": "Rare",
    "super-rare": "Super rare",
    "epic": "Épique",
    "ultra-rare": "Très rare",
    "legendary": "Légendaire"
};

// Fabrique une carte (même structure que l'ancien HTML : <div><div class="rareté">)
function creerCarte(carte) {
    const externe = document.createElement("div");
    const contenu = document.createElement("div");
    contenu.className = carte.rarete;

    const rarete = document.createElement("p");
    rarete.textContent = "carte : " + (LABELS[carte.rarete] || carte.rarete);

    const nom = document.createElement("p");
    nom.textContent = "Nom : " + carte.nom;

    const image = document.createElement("img");
    if (carte.image) {
        image.src = "/static/" + carte.image;
    }
    image.alt = carte.nom;
    image.width = 200;
    image.height = 200;

    const liste = document.createElement("ul");
    [
        "Attack : " + carte.attaque,
        "Defense : " + carte.defense,
        "type : " + (carte.type_carte || ""),
        "niveau : " + (carte.niveau || ""),
        "année : " + (carte.annee || ""),
        "statut : " + (carte.statut || "")
    ].forEach(function (texte) {
        const element = document.createElement("li");
        element.textContent = texte;
        liste.append(element);
    });

    const effet = document.createElement("p");
    effet.textContent = "Effet : " + (carte.effet || "");

    contenu.append(rarete, nom, image, liste, effet);
    externe.append(contenu);
    return externe;
}

// Exercice 6 : récupère les cartes depuis Flask et les affiche
async function chargerCartes() {
    try {
        const response = await fetch("/api/cartes");

        if (!response.ok) {
            throw new Error("Impossible de récupérer les cartes.");
        }

        const cartes = await response.json();

        conteneur.replaceChildren();
        cartes.forEach(function (carte) {
            conteneur.append(creerCarte(carte));
        });
    } catch (error) {
        conteneur.textContent = "Les cartes ont voulu se cacher ! Réessaie plus tard.";
        console.error(error);
    }
}

chargerCartes();