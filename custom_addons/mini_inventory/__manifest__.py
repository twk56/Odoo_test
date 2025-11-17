{
    "name": "Mini Inventory",
    "summary": "A lightweight inventory module for small businesses — products, stock moves, dashboard and reports",
    "version": "17.0.1.0.0",
    "author": "kkk",
    "website": "https://example.com",
    "license": "LGPL-3",
    "category": "Inventory/Operations",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "views/product_views.xml",
        "views/stock_move_views.xml",
        "views/mini_inventory_dashboard.xml",
        "reports/report_stock_template.xml",
        "reports/report_actions.xml"
    ],
    "demo": [],
    "qweb": [],
    "installable": True,
    "application": True,
    "auto_install": False
}
