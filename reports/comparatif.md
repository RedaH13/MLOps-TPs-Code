| Approche                       | F1 cl. 1 | Temps humain | Temps machine | Cout  | Explicabilite | Export  |
|--------------------------------|----------|--------------|---------------|-------|---------------|---------|
| Manuel (TP 3)                  | 0.8669   | ~2 h         | 5 min         | 0 MAD | totale        | MLflow  |
| FLAML 60 s                     | 0.8636   | 5 min        | 1 min         | 0 MAD | bonne         | MLflow  |
| Orange, Grad. Boosting         | 0.837    | 5 min        | 0.33 min      | 0 MAD | meilleur      | .pkcls  |
| KNIME, meilleur modele         | 0.819    | 10 sec       | 10.1 s        | 0 MAD | moins bon     | .knime  |
| KNIME, composant AutoML        | 0.842    | 1 min        | 2 s           | 0 MAD | Très bonne    | .knime  |

**Analyse et recommandations :**
L'approche **manuelle (TP 3)** est à recommander pour les projets critiques qui nécessitent un contrôle total du pipeline et la meilleure performance possible, malgré l'investissement humain. **FLAML** est idéal pour un prototypage "code-first" ultra-rapide avec d'excellents résultats. **Orange** brille par sa simplicité pour l'exploration visuelle et la communication rapide des idées, bien que son déploiement soit moins standard. Enfin, **KNIME** (surtout composant AutoML) s'impose pour les équipes "no-code" ou métiers désirant construire, automatiser et partager des workflows robustes en un temps record.