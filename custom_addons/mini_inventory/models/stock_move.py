from odoo import models, fields, api
from odoo.exceptions import ValidationError

class MiniStockMove(models.Model):
    _name = "mini.stock.move"
    _description = "Mini Stock Move"

    date = fields.Datetime(default=fields.Datetime.now)
    product_id = fields.Many2one("mini.product", required=True)
    move_type = fields.Selection([("in","In"),("out","Out")], default="in")
    quantity = fields.Float(required=True)
    signed_qty = fields.Float(compute="_compute_signed_qty", store=True)
    note = fields.Char()

    @api.depends("move_type","quantity")
    def _compute_signed_qty(self):
        for rec in self:
            rec.signed_qty = rec.quantity if rec.move_type == "in" else -rec.quantity

    @api.constrains("quantity")
    def _check_quantity(self):
        for rec in self:
            if rec.quantity <= 0:
                raise ValidationError("Quantity must be > 0")
