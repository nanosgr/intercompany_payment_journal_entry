# Intercompany Payment Journal Entry

## Descripción

Este módulo permite generar automáticamente asientos contables cuando se realizan pagos entre empresas de un grupo económico en Odoo.

## Características

- ✅ **Configuración parametrizable por empresa**: Cada empresa puede tener su propia configuración
- ✅ **Soporte multiempresa completo**: Funciona perfectamente en entornos con múltiples empresas
- ✅ **Detección automática de pagos intercompañía**: Identifica automáticamente cuando un pago es entre empresas del grupo
- ✅ **Configuración flexible**: Permite configurar el diario específico y las cuentas contables
- ✅ **Interfaz integrada**: Configuración accesible desde Configuración → Contabilidad

## Instalación

1. Copiar el módulo en la carpeta de addons personalizados
2. Actualizar la lista de aplicaciones en Odoo
3. Buscar "Intercompany Payment Journal Entry" en Apps
4. Hacer clic en "Instalar"

## Configuración

### Paso 1: Habilitar la funcionalidad

1. Ir a **Configuración → Contabilidad → Configuración**
2. Desplazarse hasta la sección **"Pagos Intercompañía"**
3. Activar el checkbox **"Habilitar Asientos Automáticos para Pagos Intercompañía"**

### Paso 2: Configurar parámetros

Una vez habilitada la funcionalidad, configurar los siguientes campos:

- **Diario de Pagos**: Seleccionar el diario que activará la creación automática de asientos (ej: Banco, Efectivo)
- **Cuenta de Débito**: Seleccionar la cuenta contable que se usará en la línea de débito del asiento automático
- **Cuenta de Crédito**: Seleccionar la cuenta contable que se usará en la línea de crédito del asiento automático

### Paso 3: Guardar configuración

Hacer clic en **"Guardar"** para aplicar los cambios.

## Configuración Multiempresa

Si trabajas con múltiples empresas:

1. **Cambiar a la Empresa A**:
   - Ir a Configuración → Contabilidad
   - Configurar los parámetros específicos para la Empresa A
   - Guardar

2. **Cambiar a la Empresa B**:
   - Ir a Configuración → Contabilidad
   - Configurar los parámetros específicos para la Empresa B (pueden ser diferentes)
   - Guardar

Cada empresa tendrá su propia configuración independiente.

## Uso

Una vez configurado el módulo:

1. **Crear un pago** desde Contabilidad → Proveedores → Pagos (o Clientes → Pagos)
2. **Seleccionar el diario configurado** en el campo "Diario"
3. **Seleccionar como destinatario una empresa del grupo** (el partner debe ser de tipo "Empresa")
4. **Confirmar el pago**

El módulo detectará automáticamente que es un pago intercompañía y creará un asiento contable adicional con:
- Las cuentas configuradas (débito y crédito)
- El mismo monto del pago
- Referencia al pago original
- Estado "Publicado" automáticamente

## Detección de Pagos Intercompañía

El módulo considera que un pago es intercompañía cuando:

1. El **partner del pago es de tipo "Empresa"** (campo `is_company = True`)
2. Opcionalmente, el **partner está asociado a una empresa** en el sistema (existe un registro en `res.company` con ese partner)

## Ejemplo de Configuración

### Empresa A: "Matriz S.A."

- **Diario de Pagos**: Banco Principal (BANK)
- **Cuenta de Débito**: 1105 - Cuentas por Cobrar Intercompañía
- **Cuenta de Crédito**: 2105 - Cuentas por Pagar Intercompañía

### Empresa B: "Filial S.A."

- **Diario de Pagos**: Banco Filial (BANK2)
- **Cuenta de Débito**: 1106 - Deudores Relacionados
- **Cuenta de Crédito**: 2106 - Acreedores Relacionados

## Logs y Seguimiento

El módulo registra información en los logs de Odoo:

- Cuando detecta un pago intercompañía
- Cuando crea un asiento contable automático
- Cuando ocurre un error en la creación del asiento

Para ver los logs, activar el modo desarrollador y revisar los logs del servidor.

## Solución de Problemas

### El asiento no se crea automáticamente

Verificar que:
- ✅ La funcionalidad está habilitada en Configuración → Contabilidad
- ✅ El diario del pago coincide con el diario configurado
- ✅ El partner del pago es de tipo "Empresa"
- ✅ Las cuentas de débito y crédito están configuradas
- ✅ El pago está confirmado (estado "Publicado")

### Error al confirmar el pago

Si aparece un error al confirmar el pago, verificar:
- ✅ Las cuentas configuradas existen y no están deprecadas
- ✅ Las cuentas pertenecen a la empresa correcta
- ✅ El usuario tiene permisos de contabilidad

## Traducciones

El módulo incluye traducciones completas para:

- 🇦🇷 **Español de Argentina (es_AR)**: Con voseo argentino
- 🇪🇸 **Español Genérico (es)**: Español internacional

### Activar Traducciones

1. Ir a **Configuración → Traducciones → Cargar un idioma**
2. Seleccionar **Español (AR) / Spanish (AR)**
3. Cambiar el idioma del usuario en **Configuración → Usuarios**

Para más información sobre traducciones, ver [i18n/README.md](i18n/README.md)

## Soporte Técnico

Para soporte o consultas sobre este módulo, contactar al equipo de desarrollo.

## Licencia

LGPL-3

## Autor

Vikingo Software SAS

## Versión

18.0.1.0.0 - Compatible con Odoo 18.0
