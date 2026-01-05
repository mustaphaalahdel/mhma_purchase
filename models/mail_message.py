from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
import ast

class MailMessage(models.Model):
    _inherit = 'mail.message'

    # record_ref = fields.Reference(
    #     string="Record Referenced",
    #     compute="_compute_record_ref",
    #     selection=lambda self: self._get_ref_selection(),
    # )
    
    # record_ref_name = fields.Char(
    #     string="Record Name",
    #     compute="_compute_record_ref",
    #     store=True
    # )
    
    # @api.depends('res_model', 'res_id')
    # def _compute_record_ref(self):
    #     for scheduler in self:
    #         scheduler.record_ref = False
    #         scheduler.record_ref_name = False
    #         if scheduler.res_model and scheduler.res_id:
    #             scheduler.record_ref = f"{scheduler.res_model},{scheduler.res_id}"
    #             record = self.env[scheduler.res_model].browse(scheduler.res_id)
    #             scheduler.record_ref_name = record.display_name
                
    # @api.model
    # def _get_ref_selection(self):
    #     models = self.env["ir.model"].sudo().search([])
    #     return [(model.model, model.name) for model in models]

