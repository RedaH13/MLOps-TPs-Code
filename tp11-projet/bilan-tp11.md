# TP 11 - Bilan

Parcours mobile : [Flutter / React Native]   Appareil : [navigateur / emulateur / telephone]

## Contrat (etape 3)

| Champ envoye | Type | Bornes | | Champ renvoye | Type |
| -------------- | ------ | -------- | --- | --------------- | ------ |
| montant | float | > 0 (0.01 a 1 000 000) | | fraude | int / bool |
| anciennete | int | >= 0 (0 a 600) | | probabilite | float |
| freq_24h | int | >= 0 (0 a 100) | | version_modele | str |
| nuit | int | 0 ou 1 | | id_requete | str |

Codes HTTP : `200` (Succes), `401` (Cle API manquante ou invalide), `422` (Donnees hors bornes ou mal typees), `429` (Limite de debit depassee).

## Flask vs Django (etapes 4 a 9)

| Critere | Flask (v1 / v2) | Django (MVT) |
| --------- | ----------------- | -------------- |
| Ou tourne le modele ? | Charge localement dans le site (`model.pkl`) | Separe dans l'API REST FastAPI (port 8000) |
| Validation des entrees | Absente en v1 (accepte `-5`), manuelle en v2 | Cote formulaire (`forms.py`) + API (`422`) |
| Historique / Base | Aucun stockage persistant | Base SQLite (`Verification`) + `/admin/` |
| Mise a jour du modele | Redeploiement complet du site web requis | Mise a jour de l'API uniquement (contrat stable) |

## Plan de tests (etape 17)

| # | Situation testee | Comportement attendu | Resultat observe | Statut |
| --- | ------------------ | ---------------------- | ------------------ | -------- |
| 1 | Mme Benali (1800, 30, 4, 1) | verdict, 0.8899, version, reference | Fraude probable, probabilite 0.8899 | OK |
| 2 | Saisie invalide (`montant = -5`) | Donnees saisies invalides. | Donnees saisies invalides. (HTTP 422 / formulaire bloque) | OK |
| 3 | Mauvaise cle (`cle-perdue`) | Application non autorisee. | Application non autorisee. (HTTP 401) | OK |
| 4 | Conteneur arrete (`docker stop fraude-tp11`) | Pas de connexion / Service indisponible | Pas de connexion au service. | OK |
| 5 | Serveur muet (port 8998, delai > 8 s) | Le service ne repond pas, reessayez. | Le service ne repond pas, reessayez. (timeout 8 s) | OK |
| 6 | Conteneur sans `ORIGINES_WEB` (CORS) | Pas de connexion au service. | Pas de connexion au service. (`blocked by CORS policy`) | OK |
| 7 | Formulaire Django invalide (`noValidate`) | refuse, aucune ligne dans le journal | Formulaire rejete cote serveur, 0 requete envoyee a l'API | OK |
| 8 | Telephone hors ligne / mode avion | Pas de connexion au service. | Pas de connexion au service. | OK |

## Trace (etape 16)

- Requete mobile (navigateur) : preflight `OPTIONS /v1/predict` (200 OK) suivi de `POST /v1/predict` -> `id_requete` journalise sans donnees client.
- Requete Django (serveur a serveur) : `POST /v1/predict` direct (sans `OPTIONS`) -> `id_requete` identique dans la base SQLite (`Verification`) et dans `docker logs fraude-tp11`.

Reference application : [74a9404a]   Reference Django : [3c439b8e]   Lignes du journal : [5]
