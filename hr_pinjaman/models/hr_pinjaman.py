from odoo import models, fields, api, _
from odoo.exceptions import UserError

class HrPinjaman(models.Model):
    _name = 'hr.pinjaman2'

    name = fields.Char(string='Reference')
    pegawai_id = fields.Many2one('hr.employee', string='Employee')
    
    jumlah = fields.Integer(
        string='Total Amount',
    )

    
    tenor = fields.Integer(
        string='Tenor',
    )

    
    cicilan = fields.Integer(
        string='Installment',
        compute='get_cicilan',
        store=True,
    )

    @api.depends('jumlah','tenor')
    def get_cicilan(self):
        for record in self:
            try:
                record.cicilan = record.jumlah / record.tenor
            except ZeroDivisionError:
                record.cicilan = 0

    
    mulai = fields.Date(
        string='Start Payroll Deductions',
        default=fields.Date.context_today,
    )
    
    selesai = fields.Date(
        string='Finish Payroll Deductions',
        default=fields.Date.context_today,
    )
    
    
    


    
    