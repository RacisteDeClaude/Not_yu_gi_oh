const conteneur = document.getElementById("cartes");
const selectUtilisateur = document.getElementById("utilisateur");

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

    const proprietaire = document.createElement("p");
    proprietaire.textContent = "Propriétaire : " + carte.pseudo;

    contenu.append(rarete, nom, image, liste, effet, proprietaire);

    // Modifier / Supprimer seulement sur les cartes de l'utilisateur choisi
    if (String(carte.utilisateur_id) === selectUtilisateur.value) {
        ajouterBoutons(contenu, carte);
    }

    externe.append(contenu);
    return externe;
    externe.append(contenu);
    return externe;
}

// Exercices 6, 9 et 11 : récupère les cartes de l'utilisateur choisi (avec les filtres)
async function chargerCartes() {
    const parametres = new URLSearchParams();
    parametres.set("utilisateur_id", selectUtilisateur.value);

    const filtres = { q: "f-q", rarete: "f-rarete", annee: "f-annee", note_min: "f-note" };
    Object.keys(filtres).forEach(function (cle) {
        const valeur = document.getElementById(filtres[cle]).value.trim();
        if (valeur !== "") {
            parametres.set(cle, valeur);
        }
    });

    try {
        const response = await fetch("/api/cartes?" + parametres);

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
// ---------- Exercice 7 : ajouter une carte ----------
const formulaire = document.getElementById("ajoutJeu");
const message = document.getElementById("message");
const CHAMPS = ["nom", "annee", "rarete", "type_carte", "niveau", "attaque", "defense", "effet", "statut", "image"];

formulaire.addEventListener("submit", async function (event) {
    event.preventDefault();

    // 1. JavaScript récupère les valeurs du formulaire
     const carte = { utilisateur_id: selectUtilisateur.value };
    CHAMPS.forEach(function (champ) {
        carte[champ] = document.getElementById(champ).value;
    });

    try {
        // 2. JavaScript envoie une requête POST à Flask
        const response = await fetch("/api/cartes", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(carte)
        });

        // 5. Flask répond si l'ajout a réussi
        const data = await response.json();
        message.textContent = data.message || data.error;
        message.style.color = response.ok ? "darkgreen" : "darkred";

        formulaire.addEventListener("submit", async function (event) {
    event.preventDefault();

    const id = document.getElementById("carte-id").value;

    const carte = { utilisateur_id: 1 };
    CHAMPS.forEach(function (champ) {
        carte[champ] = document.getElementById(champ).value;
    });

    try {
        // Avec un id : modification (PUT). Sans id : ajout (POST).
        const response = await fetch(id ? "/api/cartes/" + id : "/api/cartes", {
            method: id ? "PUT" : "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(carte)
        });

        const data = await response.json();
        message.textContent = data.message || data.error;
        message.style.color = response.ok ? "darkgreen" : "darkred";

        if (response.ok) {
            reinitialiserFormulaire();
            chargerCartes();
        }
    } catch (error) {
        message.textContent = "Impossible de contacter le serveur.";
        console.error(error);
    }
});
        // ---------- Exercice 8 : modifier et supprimer ----------
// Remplit le formulaire avec la carte à modifier
function remplirFormulaire(carte) {
    document.getElementById("carte-id").value = carte.id;

    CHAMPS.forEach(function (champ) {
        document.getElementById(champ).value = carte[champ] ?? "";
    });

    document.getElementById("form-titre").textContent = "Modifier la carte";
    document.getElementById("btn-submit").textContent = "Enregistrer";
    document.getElementById("btn-annuler").hidden = false;
    formulaire.scrollIntoView({ behavior: "smooth" });
}

function reinitialiserFormulaire() {
    formulaire.reset();
    document.getElementById("carte-id").value = "";
    document.getElementById("form-titre").textContent = "Ajoutez votre carte pour compléter notre collection !";
    document.getElementById("btn-submit").textContent = "Ajouter à ma bibliothèque";
    document.getElementById("btn-annuler").hidden = true;
}

document.getElementById("btn-annuler").addEventListener("click", reinitialiserFormulaire);

// Supprime une carte (requête DELETE)
async function supprimerCarte(id) {
    if (!confirm("Supprimer cette carte ?")) {
        return;
    }

    try {
        const response = await fetch("/api/cartes/" + id, { method: "DELETE" });
        const data = await response.json();

        message.textContent = data.message || data.error;
        message.style.color = response.ok ? "darkgreen" : "darkred";
        chargerCartes();
    } catch (error) {
        message.textContent = "Impossible de contacter le serveur.";
        console.error(error);
    }
}

// Ajoute les boutons Modifier et Supprimer sur une carte
function ajouterBoutons(contenu, carte) {
    const boutonModifier = document.createElement("button");
    boutonModifier.textContent = "Modifier";
    boutonModifier.addEventListener("click", function () {
        remplirFormulaire(carte);
    });

    const boutonSupprimer = document.createElement("button");
    boutonSupprimer.textContent = "Supprimer";
    boutonSupprimer.addEventListener("click", function () {
        supprimerCarte(carte.id);
    });

    contenu.append(boutonModifier, boutonSupprimer);
    // ---------- Exercice 9 : boutons Filtrer et Reset ----------
document.getElementById("btn-filtrer").addEventListener("click", chargerCartes);

document.getElementById("btn-reset").addEventListener("click", function () {
    ["f-q", "f-rarete", "f-annee", "f-note"].forEach(function (id) {
        document.getElementById(id).value = "";
    });
    chargerCartes();
});
}
// ---------- Exercice 11 : consulter la bibliothèque des autres utilisateurs ----------
async function chargerUtilisateurs() {
    try {
        const response = await fetch("/api/utilisateurs");
        const utilisateurs = await response.json();

        utilisateurs.forEach(function (utilisateur) {
            const option = document.createElement("option");
            option.value = utilisateur.id;
            option.textContent = utilisateur.pseudo;
            selectUtilisateur.append(option);
        });

        // Se souvient du dernier utilisateur choisi
        const sauvegarde = localStorage.getItem("utilisateur");
        if (sauvegarde) {
            selectUtilisateur.value = sauvegarde;
        }
    } catch (error) {
        console.error(error);
    }
}

selectUtilisateur.addEventListener("change", function () {
    localStorage.setItem("utilisateur", selectUtilisateur.value);
    chargerCartes();
});

chargerUtilisateurs().then(chargerCartes);
