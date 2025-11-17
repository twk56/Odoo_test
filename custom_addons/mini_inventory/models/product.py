from odoo import models, fields, api

class MiniCategory(models.Model):
    _name = "mini.category"
    _description = "Mini Inventory Category"
    name = fields.Char(required=True)
    description = fields.Text()

class MiniProduct(models.Model):
    _name = "mini.product"
    _description = "Mini Inventory Product"

    name = fields.Char(required=True)
    category_id = fields.Many2one("mini.category")
    default_code = fields.Char()

    cost_price = fields.Float()
    sale_price = fields.Float()

    move_ids = fields.One2many("mini.stock.move", "product_id")
    qty_on_hand = fields.Float(compute="_compute_qty_on_hand", store=True)
    stock_value = fields.Float(compute="_compute_stock_value", store=True)

    minimum_qty = fields.Float(default=5)
    can_reorder = fields.Boolean(compute="_compute_can_reorder")

    @api.depends("move_ids.signed_qty")
    def _compute_qty_on_hand(self):
        for rec in self:
            rec.qty_on_hand = sum(rec.move_ids.mapped("signed_qty"))

    @api.depends("qty_on_hand", "cost_price")
    def _compute_stock_value(self):
        for rec in self:
            rec.stock_value = rec.qty_on_hand * (rec.cost_price or 0)

    @api.depends("qty_on_hand", "minimum_qty")
    def _compute_can_reorder(self):
        for rec in self:
            rec.can_reorder = rec.qty_on_hand <= rec.minimum_qty

    def action_reorder(self):
        for rec in self:
            if not rec.can_reorder:
                # Nothing to do for this record
                continue
            qty = max(1.0, (rec.minimum_qty - rec.qty_on_hand) + 1)
            self.env['mini.stock.move'].create({
                'product_id': rec.id,
                'move_type': 'in',
                'quantity': qty,
                'note': 'Auto Reorder'
            })

    def action_report_stock(self):
        """Called from the form button. Try to trigger the ir.actions.report if it exists
        otherwise show a small client notification."""
        self.ensure_one()
        report = self.env.ref('mini_inventory.action_report_stock', False)
        if report:
            # Use the built-in helper to return the report action
            return report.report_action(self)
        # Fallback: notify the user the report is not configured
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Report not found',
                'message': 'The stock report action is not configured for this module.',
                'type': 'warning',
                'sticky': False,
            }
        }
