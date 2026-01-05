# -*- coding: utf-8 -*-
################################################################################
#
#    Cybrosys Technologies Pvt. Ltd.
#
#    Copyright (C) 2024-TODAY Cybrosys Technologies(<https://www.cybrosys.com>).
#    Author: Unnimaya C O (odoo@cybrosys.com)
#
#    You can modify it under the terms of the GNU AFFERO
#    GENERAL PUBLIC LICENSE (AGPL v3), Version 3.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU AFFERO GENERAL PUBLIC LICENSE (AGPL v3) for more details.
#
#    You should have received a copy of the GNU AFFERO GENERAL PUBLIC LICENSE
#    (AGPL v3) along with this program.
#    If not, see <http://www.gnu.org/licenses/>.
#
################################################################################
from odoo import api, fields, models


class PurchaseOrderLine(models.Model):
    """
    Model for representing purchase order lines with additional fields and
    methods.
    Inherits from 'purchase.order.line' model.
    """
    _inherit = 'purchase.order.line'

    product_config_mode = fields.Selection(
        related='product_template_id.product_config_mode',
        depends=['product_template_id'],
        help="product configuration mode")
    product_custom_attribute_value_ids = fields.One2many(
        comodel_name='product.attribute.custom.value',
        inverse_name='purchase_order_line_id',
        string="Custom Values",
        compute='_compute_custom_attribute_values',
        help="product custom attribute values",
        store=True, readonly=False, precompute=True, copy=True)

    @api.depends('product_id')
    def _compute_custom_attribute_values(self):
        """
        Checks if the product has custom attribute values associated with it,
        and if those values belong to the valid values of the product template.
        """
        for line in self:
            if not line.product_id:
                line.product_custom_attribute_value_ids = False
                continue
            if not line.product_custom_attribute_value_ids:
                continue
            valid_values = line.product_id.product_tmpl_id. \
                valid_product_template_attribute_line_ids. \
                product_template_value_ids
            # remove the is_custom values that don't belong to this template
            for attribute in line.product_custom_attribute_value_ids:
                if attribute.custom_product_template_attribute_value_id not in \
                        valid_values:
                    line.product_custom_attribute_value_ids -= attribute
                    
    # 2025-05-24 _______________________________________________________________
    price_unit_on_0p93 = fields.Float(
        string="Price Unit on 0.93",
    )
    
    @api.onchange('price_unit_on_0p93')
    def _change_price_unit(self):
        for line in self:
            line.price_unit = line.price_unit_on_0p93 / 0.93
            
    base_product_uom = fields.Many2one(
        related='product_id.uom_id',
    )
    
    # inventory_unit = fields.Char(
    #     related='product_id.inventory_unit',
    # )
    
    # supplier_id = fields.Many2one(
    #     related='order_id.supplier_id',
    # )
    
    category_id = fields.Many2one(
        string='Category',
        related='product_id.categ_id',
        store=True,
    )
    category_name = fields.Char(related='category_id.name', string='Category Name', store=True,)

    @api.model
    def default_get(self, fields_list):
        # استدعاء الديفولت الأصلي
        res = super(PurchaseOrderLine, self).default_get(fields_list)

        # إذا الحقل taxes_id موجود ضمن الحقول المطلوبة
        print(f"fields_list purchase order line: {fields_list}")
        if 'taxes_id' in fields_list:
            # البحث عن الضرائب المناسبة
            default_taxes = self.env['account.tax'].search([('tax_scope', '=', 'consu')])
            if default_taxes:
                # إضافة الضرائب للنتيجة
                res['taxes_id'] = [(6, 0, default_taxes.ids)]

        return res
    
    # override _compute_tax_id
    def _compute_tax_id(self):
        for line in self:
            line = line.with_company(line.company_id)
            fpos = line.order_id.fiscal_position_id or line.order_id.fiscal_position_id._get_fiscal_position(line.order_id.partner_id)
            # filter taxes by company
            
            taxes = line.product_id.supplier_taxes_id.filtered_domain(self.env['account.tax']._check_company_domain(line.company_id))
            if taxes:
                line.taxes_id = fpos.map_tax(taxes)
