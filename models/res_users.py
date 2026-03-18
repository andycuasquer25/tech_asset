from odoo import models, fields

class ResUsers(models.Model):
    _inherit = 'res.users'

    tech_asset_count = fields.Integer(
        string='Cantidad de Activos',
        compute='_compute_tech_asset_count'
    )

    def _compute_tech_asset_count(self):
        asset_model = self.env['tech.asset']
        for user in self:
            user.tech_asset_count = asset_model.search_count([
                ('user_id', '=', user.id)
            ])