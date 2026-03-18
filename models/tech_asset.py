from odoo import models, fields, api

class TechAsset(models.Model):
    _name = 'tech.asset'
    _description = 'Activo Tecnológico'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Nombre', required=True, tracking=True)
    asset_type = fields.Selection([
        ('laptop', 'Laptop'),
        ('monitor', 'Monitor'),
        ('periferico', 'Periférico'),
    ], string='Tipo', required=True, tracking=True)
    serial_number = fields.Char(string='Número de Serie', required=True, tracking=True)
    purchase_date = fields.Date(string='Fecha de Compra', tracking=True)
    user_id = fields.Many2one('res.users', string='Responsable', tracking=True)

    _sql_constraints = [
        ('serial_number_unique', 'unique(serial_number)', 'El número de serie debe ser único.')
    ]

    @api.model
    def create(self, vals):
        if vals.get('name'):
            vals['name'] = vals['name'].upper()
        record = super(TechAsset, self).create(vals)
        return record

    def write(self, vals):
        if vals.get('name'):
            vals['name'] = vals['name'].upper()
        res = super(TechAsset, self).write(vals)
        return res

    def action_post_message(self):
        for rec in self:
            rec.message_post(body='Se ejecutó la acción del activo tecnológico.')



            