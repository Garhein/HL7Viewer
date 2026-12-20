# HL7 Viewer

## Objectif

Page HTML `index.html` autonome pour charger localement des messages HL7 v2 au format ER7 (fichiers XML exclus) et explorer leur contenu.

## Références normatives et profil

- [Dépôt IHE France PAM](<https://github.com/Interop-Sante/ihe.iti.pam.fr>)
- [Extension nationale IHE France PAM 2.11.2 (PDF)](<https://www.interopsante.org/f/07f0be9ab9647f72a3e896fd14620eeba4b1f504/Publication-IHE_FRANCE_PAM_National_Extension_v2.11.2.pdf>)
- [Contraintes IHE France sur les types de données HL7 pour ITI, version 1.8.2 (PDF)](<https://www.interopsante.org/f/db43469b624f3039f9610d8cb6b27830ed6a9fe1/IHE_France_Constraints_on_HL7_data_types_for_ITI_V1.8.2.pdf>)
- [HL7 v2.5, standard officiel](<https://www.hl7.eu/HL7v2x/v251/hl7v251.htm>)
- [HL7 v2.5, chapitre 2A — types de données](<https://www.hl7.eu/HL7v2x/v25/std25/ch02A.html>)
- [HL7 v2.5 — index des segments et tables d’attributs](<https://www.hl7.eu/HL7v2x/v25/hl7v25segm.htm>)
- [HL7 v2.5, chapitre 3 — PV1 et données administratives](<https://www.hl7.eu/HL7v2x/v25/std25/ch03.html>)

Télécharge les fichiers dans un répertoire `metadata-sources` afin de ne pas avoir à les télécharger chaque fois que nécessaire.

## Fonctionnement général

L'utilisateur sélectionne un ou plusieurs fichiers par le biais de l'une des possibilités ci-dessous :
 - glisser/déposer (un ou plusieurs fichiers)
 - sélection d'un répertoire
 - sélection de un ou plusieurs fichiers

Tous les segments, types de données et métadonnées disponibles dans les références fournies doivent être géré(e)s de façon générique. Il ne doit y avoir aucun segment, type, champ, ... sans métadonnées.

Les métadonnées à gérer sont :
 - titre
 - type
 - longueur
 - cardinalité
 - usage

Les surcharges indiquées dans IHE PAM sont prioritaires par rapport aux informations indiquées dans HL7.

## Spécificités du champ MSH-1

Le segment MSH possède une règle de numérotation différente :
 - MSH-1 : caractère séparateur de champ lui-même (|)
 - MSH-2 : caractères d'encodage (^~\&)
 - MSH-3 : premier champ situé après les caractères d'encodage

## Structure de la page

Toute la largeur disponible sur la page doit être utilisée et la couleur principale, notamment pour les titres, est `#08735e`.

### Entête de page

Bandeau fixe contenant :
- à gauche :
  - logo avec la lettre `H`
  - titre `HL7 Viewer`
  - sous titre `LECTEUR & VALIDATEUR`
  - barre de séparation
  - titre `Explorer vos messages HL7`
  - sous titre `Décodez la structure, parcourez les données et repérez les premières non-conformités`
- à droite :
  - icône permettant de switcher entre le mode sombre et clair (icône différente selon le mode affiché)
  - pas de boir et de blanc pur
  - badge indiquant le profil actif (ex : `Profil actif IHE France PAM 2.11.2`)
- le bandeau possède une bordure du bas de 3px (couleur principale)

### Sélection des fichiers

Bandeau fixe contenant :
- à gauche :
  - une icône (ex : flèche)
  - titre `Déposez vos fichier HL7 ici`
  - sous titre `Plusieurs fichiers · ER7 à séparateurs · Traitements locaux dans ce navigateur`
- à droite :
  - bouton `Sélectionnez un répertoire`
  - bouton `Sélectionnez des fichiers`
- les marges internes à ce bandeau doivent être restreintes afin d'optimiser l'espace disponible

### Contenu principal

L'affichage du contenu principal est décomposé en deux colonnes.

#### Liste des messages

- boutons :
  - bouton `Charger un exemple` 
    - exemple complet : champs interdits, répétitions, composants, sous-composants, ...
    - si possible, charger des exemples IHE PAM
  - bouton `Vider la liste`
  - les deux boutons doivent se répartir sur la totalité de la largeur de cette colonne
- liste des messages :
  - entête :
    - titre `Messages`
    - indication du nombre de message(s) chargé(s) cadré à droite (ex : `1 message`, `6 message`)
  - liste : 
    - affichage du nom du fichier dans un badge
    - ne pas afficher le nombre de segment du message

#### Contenu du fichier sélectionné

- champ de recherche avec icône `?` (détails plus bas dans le document)
- colonne de structure du message :
  - les 3 premières lignes d'entête doivent être fixes
  - 1ère ligne d'entête :
    - titre `Structure du message`
    - switch `Afficher uniquement les champs renseignés`, non actif par défaut
    - cadré à droite :
      - badge affichant le nombre d'erreurs et d'avertissements (détails plus bas dans le document)
      - bouton `Exporter les anomalies` (détails plus bas dans le document)
      - onglets `Arbre` et `Brut`
      - bouton `Tout déplier`
      - bouton `Tout replier`
  - 2ème ligne d'entête :
    - badge indiquant le type du message (ex : `ADT^A01^ADT_A01`)
    - badge indiquant le nombre de segments
    - badge indiquant les caractères d'encodage du message
    - badge indiquant l'identifiant de contrôle du message (ex : `ID contrôle [valeur]`)
    - tous les badges doivent avoir comme couleur de fond la couleur principale
    - le fond du premier badge correspond à la couleur principale, avec le texte en blanc
    - le fond des trois derniers badges est plus clair, avec le texte dans la couleur principale
  - 3ème ligne d'entête :
    - texte `Repères`
    - badge `Champ PID-5`
    - texte `contient`
    - badge `Répétition [2]`
    - texte `contient
    - badge `Composant PID-5.1`
    - texte `éventuellement détaillé en`
    - badge `Sous-composant PID-5.1.3`
    - chaque badge porte une couleur qui sera reprise sur les éléments pour un repérage visuel plus rapide
  - chaque ligne d'entête à une bordure du bas
  - contenu du message :
    - si aucun message sélectionné : titre `Le message décodé apparaîtra ici` et sous titre `Sélectionnez un fichier pour explorer son contenu`
    - si onglet `Brut` :
      - affichage du message brut
      - la coloration des repères doit utilisée
      - le clic sur un élément redirige vers l'affichage `Arbre` avec sélection de l'élément
    - si onglet `Arbre` :
      - les segments, répétitions de champs, ... sont tous repliés par défaut
      - la bordure de gauche des éléments reprend la coloration des repères
      - l'affichage des segments, champs, ... est détaillé plus bas dans le fichier

#### Affichage des segments

- à gauche :
  - code du segment (ex : `MSH`)
  - titre du segment
  - bouton `Brut` qui affiche, au-dessus du premier champ, la valeur brut du segment
- à droite :
  - numéro du segment (ex : `#01`)
  - nombre de champs (ex : `21 champs`, `11/21 champs` lorsque seuls les champs renseignés sont affichés)
  - boutons `Déplier les champs` et `Replier les champs`
  - icône indiquant l'état plié (`+`) et déplié (`-`)
- un clic sur la ligne d'entête du segment déplie celui-ci

#### Affichage des champs

- entête du champ :
  - ligne 1 :
    - à gauche :
      - numéro du champ (ex : `MSH-1`)
      - titre du champ
      - bouton `Brut` qui affiche la valeur brut du champ, s'il s'agit d'un type complexe uniquement
      - bouton `Copier la notation` qui copie le numéro du champ (ex : `MSH-1`)
      - bouton `Copier` qui copie la valeur brute du champ
    - à droite :
      - badge indiquant le type du champ (ex : `ST`)
      - badge indiquant l'usage du champ (ex : `Requis`, `Interdit`, ...)
      - icône indiquant l'état plié (`+`) et déplié (`-`)
  - ligne 2 :
    - métadonnées alignées au niveau titre du champ
    - les métadonnées ne sont pas des badges/cartes, mais des textes simples (police plus petite qe la 1ère ligne)
    - métadonnées à afficher : 
      - type
      - longueur
      - usage
      - cardinalité
      - source
      - si liée à une table de valeur : numéro de la table et titre de celle-ci
  - un clic sur la ligne d'entête du champ déplie celui-ci
- contenu :
  - si champ de type simple (ex : `ST`) afficher la valeur immédiatement
  - si la valeur d'un champ n'est pas renseignée, afficher le texte `Aucune valeur`
  - pour les champs de type date/heure, afficher la valeur interprétée (ex : `19/12/2026`) et brute (ex : `20261219`)
  - l'affichage des répétitions, composants et sous-composants suit les mêmes principes
  - gestion des répétitions :
    - répliées par défaut
    - numérotée (ex : `Répétition 1/12`)
    - un clic sur le libellé de la répétition ouvre celle-ci (avec icônes `+` et `-` en bout de ligne pour visualiser l'état)
 
L'usage d'un champ peut être interdit. Les surcharges indiquées dans IHE PAM sont prioritaires par rapport aux informations indiquées dans HL7.

Un champ interdit doit avoir :
 - un fond rouge
 - une bordure gauche rouge plus foncée que le fond
 - un badge "Interdit" (sans icône), qui en principe est issu de l'usage du champ

## Champ de recherche

Le champ de recherche et son icône d'aide sont centrés dans la colonne, le champ utilisant environ 60% de la largeur disponible.

Règles de fonctionnement :
- recherche sur la structure du message (segment, champ, répétition, composant, sous composant)
- recherche sur le contenu du message
- exécutée lors de l'appui sur `Entrée`, puis `Entrée` permet de passer à l'occurrence suivante
- le champ est vidé avec la touche `Echap`
- l'élément sur lequel se positionne la recherche est surligné pour un meilleur repérage visuel

La recherche sur les segments, champs, répétitions, composants, ... se base sur les notations HL7 ci-dessous :
 - segment : PID
 - champ : PID-5
 - répétition : PID-5[2] (indice de départ = 1)
 - composant : PID-5.1
 - sous-composant : PID-5.1.3

Une bulle d'aide, placée à droite du change (icône `?`) liste les règles et les notations prises en charge. Si l'élément (segment, champ, ...) n'est pas trouvé, un message est affiché sur la droite, à côté de la bulle d'aide.

## Erreurs et avertissements

### Éléments pris en compte

- longueur des champs
- usage : interdit renseigné, obligatoire non renseigné, ...
- cardinalité

### Détails des erreurs et avertissements

Un clic sur le badge de récapitulatif ouvre un tiroir sur la droite de l'écran, et qui affiche :
- un badge `Tout`
- un badge `Erreurs`
- un badge `Avertissements`
- liste des erreurs/avertissements :
  - numéro du champ
  - titre du champ
  - informations sur l'erreur/avertissement
- un clic sur un élément affiche celui-ci dans l'arbre et le surligne (comme la recherche)

## Export des anomalies

- fichier Excel dont le nom correspond au nom du fichier
- exporte uniquement les erreurs/avertissements du fichier sélectionné
- les textes uniquement composés de chiffres ne doivent pas être affichés avec une notation scientifique
- les colonnes reprennent les éléments du tiroir des erreurs/avertissements

## Autres éléments

- les caractères d'échappement doivent être gérés pour l'affichage des valeurs