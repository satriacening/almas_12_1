from odoo import models, fields, api, _
from odoo.exceptions import UserError

class Employee(models.Model):
    _name = "hr.employee"
    _inherit = "hr.employee"
    
    
    ptkp = fields.Selection(
        string='PTKP',
        selection=[('TK/0', 'TK/0'), ('TK/1', 'TK/1'),
                    ('TK/2', 'TK/2'), ('TK/3', 'TK/3'),
                    ('K/0', 'K/0'), ('K/1', 'K/1'),
                    ('K/2', 'K/2'),
            ]
        )
    