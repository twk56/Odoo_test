from odoo import http, fields
from odoo.http import request

class MiniInventoryDashboard(http.Controller):
    @http.route('/mini_inventory/dashboard', type='json', auth='user')
    def dashboard(self):
        Product = request.env['mini.product']
        Move = request.env['mini.stock.move']

        return {
            'products': Product.search_count([]),
        }
