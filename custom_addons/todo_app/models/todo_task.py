from odoo import models, fields

class TodoTask(models.Model):
    _name = "todo.task"
    _description = "To-Do Task"

    name = fields.Char("Task", required=True)
    deadline = fields.Date("Deadline")
    description = fields.Text("Description")
    is_done = fields.Boolean("Done?", default=False)