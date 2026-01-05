# Copyright 2021 Tecnativa - Ernesto Tejeda
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, fields, models


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"
    

    def write(self, vals):
        no_updated = self.filtered(lambda r: r.state not in ["purchase", "done"])
        res = super().write(vals)
        if vals.get("state", "") in ["purchase", "done"]:
            no_updated.mapped("order_line").update_supplierinfo_price()
        return res


class PurchaseOrderLine(models.Model):
    _inherit = "purchase.order.line"

    @api.model_create_multi
    def create(self, vals_list):
        res = super().create(vals_list)
        res.update_supplierinfo_price()
        return res

    def write(self, vals):
        res = super().write(vals)
        if vals.get("price_unit"):
            self.update_supplierinfo_price()
        return res

    def update_supplierinfo_price(self):
        for line in self.filtered(
            lambda r: not r.display_type and r.order_id.state in ["purchase", "done"]
        ):
            line._update_supplierinfo(seller=None)
            # domain = [
            #     ("partner_id", "=", line.partner_id.id),
            #     ("product_id", "=", line.product_id.id),
            #     ("date_order", ">", line.date_order),
            # ]
            # if not self.env["purchase.order.line"].search_count(domain, limit=1):
            #     params = {"order_id": line.order_id}
            #     seller = line.product_id._select_seller(
            #         partner_id=line.partner_id,
            #         quantity=line.product_qty,
            #         date=line.order_id.date_order and line.order_id.date_order.date(),
            #         uom_id=line.product_uom,
            #         params=params,
            #     )
            #     if seller:
            #         line._update_supplierinfo(seller)

    def _update_supplierinfo(self, seller):
        self.ensure_one()
        # new_seller_price = self.price_unit
        # # convert according to the currency if necessary
        # if self.currency_id and self.currency_id != seller.currency_id:
        #     new_seller_price = self.currency_id._convert(
        #         new_seller_price,
        #         seller.currency_id,
        #         seller.company_id,
        #         self.date_order or fields.Date.today(),
        #     )
        # # convert according to the UoM if necessary
        # if self.product_uom and self.product_uom != seller.product_uom:
        #     new_seller_price = self.product_uom._compute_price(
        #         new_seller_price, seller.product_uom
        #     )
        # Set price
        print(f"self.product_template_id.id: {self.product_template_id.id}")
        print(f"self.product_template_id.name: {self.product_template_id.name}")
        print(f"self.product_id.name: {self.product_id.name}")
        print(f"self.partner_id.name: {self.partner_id.name}")
        print(f"self.order_id.name: {self.order_id.name}")
        
        supplierinfo = self.env['product.supplierinfo'].sudo().search([
            ('partner_id', '=', self.partner_id.id), 
            ('product_id', '=', self.product_id.id),
        ])
        if supplierinfo:
            supplierinfo.sudo().write({
                'min_qty': 1.0,
                'price': self.price_unit,
                'currency_id': self.currency_id.id,
                'discount': self.discount,
            })
        else:
            supplierinfoEmptyProduct = self.env['product.supplierinfo'].sudo().search([
                ('partner_id', '=', self.partner_id.id), 
                ('product_tmpl_id', '=', self.product_template_id.id),
                ('product_id', '=', False),
            ])
            supplierinfoEmptyProduct.sudo().unlink()
            self.env['product.supplierinfo'].sudo().create({
                'partner_id': self.partner_id.id,
                'product_id': self.product_id.id,
                'min_qty': 1.0,
                'price': self.price_unit,
                'currency_id': self.currency_id.id,
                'discount': self.discount,
            })
        



        # if new_seller_price != seller.price:
        #     seller.sudo().price = new_seller_price
        # if self.discount != seller.discount:
        #     seller.sudo().discount = self.discount
