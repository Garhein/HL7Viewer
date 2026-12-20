# Données embarquées HL7

`index.html` embarque `metadata-sources/hl7-v2.5-metadata.json` dans un bloc JSON. Pour régénérer les données à partir des sources conservées :

```powershell
python extract_pdf_text.py
python generate_metadata.py
python embed_metadata.py
```

Les métadonnées HL7 v2.5 sont extraites des index de segments, des 150 tables de segments disponibles, du chapitre 2A et de l’index des tables de valeurs. Les définitions IHE PAM 2.11.2 et les contraintes nationales des types 1.8.2 sont appliquées comme surcharges prioritaires lorsqu’elles sont présentes dans les documents.
