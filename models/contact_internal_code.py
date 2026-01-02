from odoo import models, fields, api
import logging

_logger = logging.getLogger(__name__)

class ResPartner(models.Model):
    _inherit = 'res.partner'

    internal_code = fields.Char(
        string='Codigo Interno',
        help='Internal reference code for the contact',
        copy=False,
        index=True
    )

    _sql_constraints = [
        ('internal_code_uniq', 'unique(internal_code)', 'Internal Code must be unique!'),
    ]

    @api.model
    def create(self, vals):
        if not vals.get('internal_code'):
            seq = self.env.ref('contact_internal_code.seq_res_partner_internal_code', raise_if_not_found=False)
            if seq:
                # El padding ya lo maneja ir.sequence, pero forzamos a 4 dígitos por si acaso
                code = seq.next_by_id()
                if code and len(code) < 4:
                    code = str(code).zfill(4)
                vals['internal_code'] = code
            else:
                _logger.warning("No se encontró la secuencia para internal_code.")
        return super().create(vals)