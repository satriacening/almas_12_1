from odoo import models, fields, api, _
from odoo.exceptions import UserError

class Employee(models.Model):
    _name = "hr.employee"
    _inherit = "hr.employee"

    kasbon_id = fields.Many2one('hr.pinjaman', string='Kasbon')

    cicilan = fields.Float(
        string='Cicilan'

    )
  
    mulai = fields.Date(
        string='Mulai Pemotongan',
        default=fields.Date.context_today,
    )

    
    selesai = fields.Date(
        string='Bulan Akhir Pemotongan',
        default=fields.Date.context_today,
    )
    
    
    @api.onchange('kasbon_id')
    def get_cicilan(self):
        self.cicilan = self.kasbon_id.cicilan
        self.mulai = self.kasbon_id.mulai
        self.selesai = self.kasbon_id.selesai

