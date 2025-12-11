import logging
from odoo import models, _
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class AccountPayment(models.Model):
    _inherit = 'account.payment'

    def action_post(self):
        """
        Override del método action_post para crear asientos contables automáticos
        cuando se confirman pagos entre empresas del grupo económico.
        """
        res = super(AccountPayment, self).action_post()

        for payment in self:
            # Verificar si la funcionalidad está habilitada para esta empresa
            if not payment.company_id.intercompany_payment_enabled:
                continue

            # Verificar si el pago es del diario configurado
            if not payment.company_id.intercompany_payment_journal_id:
                continue

            if payment.journal_id != payment.company_id.intercompany_payment_journal_id:
                continue

            # Verificar si es un pago intercompañía
            if not self._is_intercompany_payment(payment):
                continue

            # Crear el asiento contable automático
            try:
                self._create_intercompany_journal_entry(payment)
            except Exception as e:
                _logger.error(
                    'Error al crear asiento contable automático para el pago %s: %s',
                    payment.name, str(e)
                )
                # Opcionalmente, puedes descomentar la siguiente línea para que falle el pago
                # raise UserError(_('Error al crear el asiento contable automático: %s') % str(e))

        return res

    def _is_intercompany_payment(self, payment):
        """
        Determina si un pago es intercompañía (entre empresas del grupo económico).
        
        Un pago se considera intercompañía si:
        1. El partner es una empresa (is_company = True)
        2. Opcionalmente, el partner tiene una empresa asociada en el sistema
        
        Args:
            payment: Registro de account.payment
            
        Returns:
            bool: True si es un pago intercompañía, False en caso contrario
        """
        if not payment.partner_id:
            return False

        # Verificar si el partner es una empresa
        if not payment.partner_id.is_company:
            return False

        # Verificación adicional: el partner podría tener una empresa asociada
        # Esto es útil si tienes configuradas las empresas del grupo como partners
        # que están vinculados a registros de res.company
        
        # Buscar si existe una empresa con el mismo partner
        company = self.env['res.company'].search([
            ('partner_id', '=', payment.partner_id.id)
        ], limit=1)

        if company:
            _logger.info(
                'Pago intercompañía detectado: %s (Empresa origen: %s, Empresa destino: %s)',
                payment.name, payment.company_id.name, company.name
            )
            return True

        # Si no hay empresa asociada pero es un partner tipo empresa,
        # también lo consideramos intercompañía
        _logger.info(
            'Pago a empresa detectado: %s (Partner: %s)',
            payment.name, payment.partner_id.name
        )
        return True

    def _create_intercompany_journal_entry(self, payment):
        """
        Crea un asiento contable automático para un pago intercompañía.
        
        Args:
            payment: Registro de account.payment
            
        Returns:
            account.move: El asiento contable creado
            
        Raises:
            UserError: Si faltan configuraciones necesarias
        """
        company = payment.company_id

        # Validar que las cuentas estén configuradas
        if not company.intercompany_payment_debit_account_id:
            raise UserError(_(
                'No se ha configurado la cuenta de débito para pagos intercompañía '
                'en la empresa %s. Por favor, configure la cuenta en '
                'Configuración → Contabilidad.'
            ) % company.name)

        if not company.intercompany_payment_credit_account_id:
            raise UserError(_(
                'No se ha configurado la cuenta de crédito para pagos intercompañía '
                'en la empresa %s. Por favor, configure la cuenta en '
                'Configuración → Contabilidad.'
            ) % company.name)

        # Preparar los valores del asiento contable
        move_vals = {
            'move_type': 'entry',
            'journal_id': payment.journal_id.id,
            'date': payment.date,
            'ref': _('Asiento automático - Pago intercompañía %s') % payment.name,
            'company_id': company.id,
            'line_ids': [
                # Línea de débito
                (0, 0, {
                    'account_id': company.intercompany_payment_debit_account_id.id,
                    'partner_id': payment.partner_id.id,
                    'name': _('Pago intercompañía - %s') % payment.name,
                    'debit': payment.amount,
                    'credit': 0.0,
                    'company_id': company.id,
                }),
                # Línea de crédito
                (0, 0, {
                    'account_id': company.intercompany_payment_credit_account_id.id,
                    'partner_id': payment.partner_id.id,
                    'name': _('Pago intercompañía - %s') % payment.name,
                    'debit': 0.0,
                    'credit': payment.amount,
                    'company_id': company.id,
                }),
            ],
        }

        # Crear el asiento contable
        AccountMove = self.env['account.move']
        move = AccountMove.create(move_vals)

        # Publicar el asiento automáticamente
        move.action_post()

        _logger.info(
            'Asiento contable automático creado: %s para el pago %s (Monto: %s %s)',
            move.name, payment.name, payment.amount, payment.currency_id.name
        )

        return move
