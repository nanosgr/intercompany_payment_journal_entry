from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    # Campo para habilitar/deshabilitar la funcionalidad
    intercompany_payment_enabled = fields.Boolean(
        string='Habilitar Asientos Automáticos para Pagos Intercompañía',
        related='company_id.intercompany_payment_enabled',
        readonly=False,
        help='Activa la creación automática de asientos contables cuando se realizan '
             'pagos entre empresas del grupo económico.'
    )

    # Diario que activará la creación de asientos
    intercompany_payment_journal_id = fields.Many2one(
        comodel_name='account.journal',
        string='Diario de Pagos Intercompañía',
        related='company_id.intercompany_payment_journal_id',
        readonly=False,
        domain="[('company_id', '=', company_id), ('type', 'in', ['bank', 'cash'])]",
        help='Selecciona el diario que activará la creación automática de asientos. '
             'Solo se crearán asientos para pagos registrados en este diario.'
    )

    # Cuenta de débito
    intercompany_payment_debit_account_id = fields.Many2one(
        comodel_name='account.account',
        string='Cuenta de Débito',
        related='company_id.intercompany_payment_debit_account_id',
        readonly=False,
        domain="[('company_id', '=', company_id), ('deprecated', '=', False)]",
        help='Cuenta contable que se usará en la línea de débito del asiento automático.'
    )

    # Cuenta de crédito
    intercompany_payment_credit_account_id = fields.Many2one(
        comodel_name='account.account',
        string='Cuenta de Crédito',
        related='company_id.intercompany_payment_credit_account_id',
        readonly=False,
        domain="[('company_id', '=', company_id), ('deprecated', '=', False)]",
        help='Cuenta contable que se usará en la línea de crédito del asiento automático.'
    )


class ResCompany(models.Model):
    _inherit = 'res.company'

    intercompany_payment_enabled = fields.Boolean(
        string='Habilitar Asientos Automáticos para Pagos Intercompañía',
        default=False,
        help='Activa la creación automática de asientos contables cuando se realizan '
             'pagos entre empresas del grupo económico.'
    )

    intercompany_payment_journal_id = fields.Many2one(
        comodel_name='account.journal',
        string='Diario de Pagos Intercompañía',
        company_dependent=True,
        help='Diario que activará la creación automática de asientos.'
    )

    intercompany_payment_debit_account_id = fields.Many2one(
        comodel_name='account.account',
        string='Cuenta de Débito',
        company_dependent=True,
        help='Cuenta contable para la línea de débito del asiento automático.'
    )

    intercompany_payment_credit_account_id = fields.Many2one(
        comodel_name='account.account',
        string='Cuenta de Crédito',
        company_dependent=True,
        help='Cuenta contable para la línea de crédito del asiento automático.'
    )
