const liste = document.getElementById("top5");

// Exercice 10 : affiche les 5 cartes avec la meilleure attaque
async function chargerTop5() {
    // Même utilisateur que celui choisi sur la page principale (1 par défaut)
    const utilisateur = localStorage.getItem("utilisateur") || 1;

    try {
        const response = await fetch("/api/top5?utilisateur_id=" + utilisateur);

        if (!response.ok) {
            throw new Error("Impossible de récupérer le Top 5.");
        }

        const cartes = await response.json();

        liste.replaceChildren();
        cartes.forEach(function (carte) {
            const element = document.createElement("li");

            const image = document.createElement("img");
            if (carte.image) {
                image.src = "/static/" + carte.image;
            }
            image.alt = carte.nom;
            image.width = 80;
            image.height = 80;

            const texte = document.createElement("span");
            texte.textContent = carte.nom + " — Attaque : " + carte.attaque;

            element.append(image, texte);
            liste.append(element);
        });
    } catch (error) {
        liste.textContent = "Impossible de charger le Top 5.";
        console.error(error);
    }
}

chargerTop5();