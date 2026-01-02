import logging
from odoo import api, SUPERUSER_ID

def init_internal_code_sequence(cr, registry):
    env = api.Environment(cr, SUPERUSER_ID, {})
    Partner = env['res.partner']
    seq = env.ref('contact_internal_code.seq_res_partner_internal_code', raise_if_not_found=False)
    if not seq:
        logging.getLogger(__name__).error("No se encontró la secuencia para internal_code.")
        return

    partners = Partner.search([('internal_code', '!=', False)])
    max_code = 0
    ignored = 0
    for partner in partners:
        try:
            code = int(partner.internal_code)
            if code > max_code:
                max_code = code
        except (ValueError, TypeError):
            ignored += 1
    seq.write({'number_next_actual': max_code + 1})
    logging.getLogger(__name__).info(
        "Secuencia internal_code inicializada en %s (ignorados %s códigos no numéricos o vacíos)",
        max_code + 1, ignored
    )
