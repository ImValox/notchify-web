# Traductions du site

Les textes des 6 langues (fr, en, de, es, ja, zh-Hans, comme dans l'app) sont dans `strings.py`.
Les pages sont générées à partir de `templates/`.

Après une modification :

```bash
python3 tools/build.py
```

Le script régénère `index.html`, `privacy.html`, `support.html` (texte français par défaut)
et `assets/i18n.js` (toutes les langues). La langue est choisie automatiquement
selon le navigateur, ou via le sélecteur / le paramètre `?lang=en`.
