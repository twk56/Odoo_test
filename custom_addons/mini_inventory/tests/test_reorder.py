from odoo.tests.common import TransactionCase

class TestMiniInventoryReorder(TransactionCase):
    def setUp(self):
        super(TestMiniInventoryReorder, self).setUp()
        self.Product = self.env['mini.product']

    def test_reorder_creates_stock_move(self):
        # create a product with qty_on_hand low
        p = self.Product.create({
            'name': 'Test Product',
            'minimum_qty': 5.0,
        })
        # ensure computed fields available by recomputing
        p._compute_qty_on_hand()
        p._compute_can_reorder()
        # force a reorder
        p.action_reorder()
        moves = self.env['mini.stock.move'].search([('product_id','=',p.id)])
        self.assertTrue(moves, 'Reorder should have created at least one stock move')
