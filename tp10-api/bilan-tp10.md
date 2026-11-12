@'

# TP 10 - Bilan

## Mesures (etapes 6 et 7)

| Mesure                          | req/s | mediane | p95 |
|---------------------------------|-------|---------|-----|
| Modele charge une seule fois    | 5     | 2072    | 2104|
| Modele recharge a chaque appel  | 3     | 2146    | 2199|
| 1 processus, 20 clients         | 9     | 2117    | 2435|
| 2 processus, 20 clients         | 18    | 1010    | 1213|

## Securite (etapes 9 a 16)

| Pratique             | Attaque            | Brouillon | Version securisee |
|----------------------|--------------------|-----------|-------------------|
| 1 HTTPS              | espion             | Clé et dossier lus en clair | Ne voit que des octets chiffrés |
| 2 Cle d'API          | dictionnaire       | Tombe en 11 essais (clé faible) | Résiste (clé aléatoire, temps constant) |
| 3 Secrets            | docker history     | Clé visible dans l'historique (ENV) | Aucune ligne, aucune clé dans l'image |
| 4 Validation         | entrees piegees    | Accepte des absurdités ou plante (500) | Refuse tout immédiatement avec 422 |
| 5 Limite de debit    | 100 requetes       | Traite toutes les requêtes | Bloque les requêtes excédentaires (429) |
| 6 Erreurs discretes  | montant = abc      | Fuit 5420 caractères de trace | Rejet propre (422) ou générique (500) |
| 7 Sans privileges    | touch dans models/ | Succès (exécution en root) | Permission denied (utilisateur app) |
| 8 Journal            | lecture des logs   | Clé et données du client en clair | ID, proba, durée et traces d'attaques (401, 429) |
