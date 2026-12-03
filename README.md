# Mission Zéro Accident

Jeu mobile SST, Compétence 6.

## Publication avec GitHub Pages

1. Créer un dépôt GitHub.
2. Déposer `index.html` et `.nojekyll` à la racine du dépôt.
3. Dans **Settings > Pages**, choisir **Deploy from a branch**.
4. Sélectionner la branche de publication et le dossier racine `/`, puis enregistrer.
5. Une fois l'adresse GitHub Pages publiée, utiliser `generate_qr.py` pour produire le QR code définitif.

## QR code définitif

Le QR code doit contenir l'URL publique exacte du site publié. Exemple d'utilisation locale :

    python generate_qr.py "https://VOTRE-COMPTE.github.io/VOTRE-DEPOT/"

Le script génère `qr-code-mission-zero-accident.png`.

## Export des résultats

À la fin du quiz, le bouton **Exporter mon score** télécharge un fichier CSV contenant le score final et le détail des 18 missions. Le bouton **Partager mon résultat** utilise le partage natif du téléphone lorsqu'il est disponible, avec copie de secours dans le presse-papiers.
