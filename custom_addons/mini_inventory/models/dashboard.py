from odoo import models, fields, api


class MiniInventoryDashboard(models.TransientModel):
    _name = 'mini.inventory.dashboard'
    _description = 'Mini Inventory Dashboard'

    total_products = fields.Integer(string='Total Products', compute='_compute_totals')
    total_qty = fields.Float(string='Total Quantity on Hand', compute='_compute_totals')
    total_stock_value = fields.Float(string='Total Stock Value', compute='_compute_totals')
    products_below_min = fields.Integer(string='Products Below Min Qty', compute='_compute_totals')

    @api.model
    def _get_products(self):
        return self.env['mini.product'].search([])

    def _compute_totals(self):
        products = self._get_products()
        for rec in self:
            rec.total_products = len(products)
            rec.total_qty = sum(products.mapped('qty_on_hand'))
            rec.total_stock_value = sum(products.mapped('stock_value'))
            rec.products_below_min = len(products.filtered(lambda p: p.qty_on_hand <= (p.minimum_qty or 0)))

    def action_open_products_graph(self):
        return {
            'name': 'Stock Overview',
            'type': 'ir.actions.act_window',
            'res_model': 'mini.product',
            'view_mode': 'graph,pivot,tree,form',
            'target': 'current',
        }
