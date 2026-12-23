# Notes de version

## 1.2.0 — 23 décembre 2026

### Corrections

- Extraction des métadonnées des segments `ROL`, `NK1`.

### Évolutions

- Ajout d’une modale pour coller un message HL7 brut et l’ajouter à la liste.
  - Vérification que le segment d’entête `MSH` est le premier segment du message ;
  - Effacement du contenu de la modale à son ouverture et à sa fermeture.
- Améliorations de l’affichage du message dans l’onglet `Brut` :
  - Soulignement rouge des champs en erreur et orange des champs avec avertissement ;
  - Coloration des séparateurs HL7 selon les repères ;
  - Suppression du cadre au survol ;
  - Ajout d’infobulles sur les champs, composants et sous-composants, avec leur notation et leurs métadonnées ;
  - Affichage des informations du champ parent au survol d’un composant ou sous-composant ;
  - Clic sur un élément de l’onglet `Brut` pour le retrouver dans l’arbre.
- Chargement d'exemples supplémentaires : PAM A01, A02, A03 et ORU R01.
- Extraction des métadonnées des segments `ZBE`, `ZFA`, `ZFV`, `ZFM`, `ZFD` et `ZFS`.

## 1.1.0 — 21 décembre 2026

### Corrections

- Nombre d'occurrences trouvées par la recherche : exclusion des conteneurs de valeur des cibles de la recherche.
- Champ `MSH-2` exclu du contrôle de cardinalité : faux positif dû au caractère d'encodage `~`.
- Remplacement du terme `Opcional` par `Optionnel`.
- Export Excel des erreurs/avertissements : ajout de la valeur.

### Évolutions

- Amélioration sur la gestion du bouton d'ouverture du tiroir des erreurs/avertissements :
  - Modification du visuel ;
  - Visible si un fichier est sélectionné et s'il y a des erreurs ou avertissement.
- Améliorations sur la présentation du tiroir des erreurs et avertissements :
  - Retrait du titre ;
  - Remplacement du bouton de fermeture par une icône ;
  - Fermeture avec la touche `Echap`
  - Boutons `Tout`, `Erreurs` et `Avertissements` remplacés par des onglets, remplaçant le titre.
  - Ajout du nombre sur chaque onglet.
- Affichage des détails de l'erreur ou de l'avertissement au niveau de l'élément concerné dans l'arbre.
- Champs interdits : seule la ligne d'entête est sur fond rouge.

## 1.0.0 — 19 décembre 2026

### Évolutions

- Première version de HL7 Viewer pour charger et parcourir des messages HL7 au format `ER7`.
- Affichage structuré des segments, champs, répétitions, composants et sous-composants, avec leurs métadonnées.
- Recherche dans la structure et le contenu du message, avec navigation entre les occurrences.
