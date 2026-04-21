# mm_product_multi_barcode_search

Extension minimale de [`product_multi_barcode`](https://github.com/OCA/product-attribute/tree/18.0/product_multi_barcode)
(OCA/Camptocamp, v18.0.1.0.1) pour inclure les barcodes additionnels dans la
recherche par nom (`name_search`) sur `product.template`.

## Contexte

Le module OCA `product_multi_barcode` permet d'associer plusieurs codes-barres
à un même produit (ref fournisseur, MPN fabricant, GTIN externe, etc.) via la
table `product.barcode` (one2many `barcode_ids`).

Le module surcharge `product.product._name_search` pour que ces barcodes
additionnels soient trouvés lors d'un scan dans l'app Inventaire / Barcode /
Réception (qui utilisent bien `product.product`).

**Ce qu'il ne couvre pas** : les widgets Many2one de sélection de produit sur
les **lignes de devis, bons de commande fournisseur, factures** utilisent
`product.template.name_search`, qui n'est pas patché par le module OCA.
Conséquence : taper ou scanner un barcode additionnel dans un devis ne
retourne aucun résultat.

## Ce que fait ce module

Surcharge `_name_search` sur :

- `product.template` → ajoute `barcode_ids.name` et
  `product_variant_ids.barcode_ids.name` à la recherche
- `product.product` → renforce avec `barcode_ids.name` (double sécurité,
  l'OCA le fait déjà)

La surcharge est **additive** : les résultats du `super()` sont conservés,
les matches par barcode additionnel sont ajoutés après, sans doublons, avec
respect de `limit`.

## Installation

Déposer le dossier dans l'addons path Odoo puis :

```
Apps → Update Apps List → installer "Mobius Product Multi-Barcode Search"
```

Le module est `auto_install = True` : s'il est présent dans l'addons path et
que `product_multi_barcode` est installé, il s'activera automatiquement au
prochain redémarrage / update.

## Compatibilité

- Odoo : 18.0
- Dépend de : `product_multi_barcode` (OCA v18.0.1.0.1+)

## Roadmap

À supprimer dès qu'une PR upstream comble le trou dans
`product_multi_barcode` officiel. Tracking : TODO (ouvrir issue OCA).
