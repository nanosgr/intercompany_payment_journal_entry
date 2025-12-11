{
    'name': 'Intercompany Payment Journal Entry',
    'version': '18.0.1.0.0',
    'category': 'Accounting/Accounting',
    'summary': 'Genera asientos contables automáticos para pagos entre empresas del grupo económico',
    'description': """
Asientos Contables Automáticos para Pagos Intercompañía
========================================================

Este módulo permite generar automáticamente asientos contables cuando se realizan
pagos entre empresas de un grupo económico.

Características principales:
-----------------------------
* Configuración parametrizable por empresa
* Soporte multiempresa completo
* Detección automática de pagos intercompañía
* Configuración de diario específico que activa la creación de asientos
* Configuración de cuentas contables de débito y crédito por empresa
* Interfaz de usuario integrada en Configuración de Contabilidad

Configuración:
--------------
1. Ir a Configuración → Contabilidad → Configuración
2. En la sección "Pagos Intercompañía":
   - Activar la funcionalidad
   - Seleccionar el diario de pagos
   - Configurar la cuenta de débito
   - Configurar la cuenta de crédito
3. Guardar la configuración

Uso:
----
Una vez configurado, el módulo detectará automáticamente cuando se realiza un pago
a una empresa del grupo económico usando el diario configurado, y creará un asiento
contable adicional con las cuentas especificadas.
    """,
    'author': 'Vikingo Software SAS',
    'website': 'https://gestion.vikingosoftware.com/',
    'license': 'LGPL-3',
    'depends': [
        'account',
        'base',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/res_config_settings_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
