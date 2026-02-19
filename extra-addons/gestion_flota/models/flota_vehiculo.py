from odoo import models, fields, api


class FlotaVehiculo(models.Model):
    _name = 'flota.vehiculo'
    _description = 'Gestión de Vehículos de la Flota'

    modelo = fields.Char(string='Modelo', required=True)
    matricula = fields.Char(string='Matrícula', required=True)
    fecha_compra = fields.Date(string='Fecha de Compra')

    tipo_motor = fields.Selection([
        ('diesel', 'Diesel'),
        ('gasolina', 'Gasolina'),
        ('hibrido', 'Híbrido'),
        ('electrico', 'Eléctrico')
    ], string='Tipo de Motor', default='diesel')

    kilometraje = fields.Integer(string='Kilometraje')

    necesita_revision = fields.Boolean(
        string='Necesita Revisión',
        compute='_compute_necesita_revision',
        store=True
    )

class ResPartner(models.Model):
    _inherit = 'res.partner'

    @api.depends('kilometraje')
    def _compute_necesita_revision(self):
        for record in self:
            if record.kilometraje and record.kilometraje > 15000:
                record.necesita_revision = True
            else:
                record.necesita_revision = False







