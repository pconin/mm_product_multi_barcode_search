{
    "name": "Mobius Product Multi-Barcode Search",
    "version": "18.0.1.0.0",
    "category": "Inventory/Inventory",
    "summary": "Include additional barcodes in product.template name_search",
    "description": """
Extends product.template.name_search so that scanning or typing an
additional barcode (from OCA product_multi_barcode) in quote / RFQ /
sale order / purchase order product fields returns the matching product.

Without this patch, only the main product.template.barcode is searched,
and additional barcodes stored in product.barcode / barcode_ids are
ignored at the template level (they work on product.product).
    """,
    "author": "Mobius Marine",
    "depends": ["product_multi_barcode"],
    "data": [],
    "installable": True,
    "application": False,
    "auto_install": True,
    "license": "LGPL-3",
}
