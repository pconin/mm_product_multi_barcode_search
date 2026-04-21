from odoo import models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    def _name_search(self, name, domain=None, operator="ilike", limit=None, order=None):
        ids = super()._name_search(name, domain, operator, limit, order)
        if not name or operator in ("not ilike", "!=", "not in"):
            return ids

        base_domain = list(domain or [])
        extra_domain = base_domain + [
            "|",
            ("barcode_ids.name", operator, name),
            ("product_variant_ids.barcode_ids.name", operator, name),
        ]
        extra = self._search(extra_domain, limit=limit, order=order)
        if not extra:
            return ids

        seen = set(ids)
        merged = list(ids)
        for rid in extra:
            if rid not in seen:
                merged.append(rid)
                seen.add(rid)
        if limit:
            merged = merged[:limit]
        return merged


class ProductProduct(models.Model):
    _inherit = "product.product"

    def _name_search(self, name, domain=None, operator="ilike", limit=None, order=None):
        ids = super()._name_search(name, domain, operator, limit, order)
        if not name or operator in ("not ilike", "!=", "not in"):
            return ids

        base_domain = list(domain or [])
        extra_domain = base_domain + [("barcode_ids.name", operator, name)]
        extra = self._search(extra_domain, limit=limit, order=order)
        if not extra:
            return ids

        seen = set(ids)
        merged = list(ids)
        for rid in extra:
            if rid not in seen:
                merged.append(rid)
                seen.add(rid)
        if limit:
            merged = merged[:limit]
        return merged
