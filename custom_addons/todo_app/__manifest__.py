{
    "name": "To-Do App",
    "version": "1.0",
    "summary": "Simple To-Do list for learning Odoo",
    "category": "Productivity",
    "author": "kkk",
    "depends": ["base"],
    "data": [
        'security/ir.model.access.csv',
        "views/todo_task_views.xml",
    ],
    "installable": True,
    "application": True,
}