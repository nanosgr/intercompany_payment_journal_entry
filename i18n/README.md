# Traducciones / Translations

Este directorio contiene los archivos de traducción para el módulo `intercompany_payment_journal_entry`.

## Archivos Disponibles

### es_AR.po - Español de Argentina
Traducción completa al español argentino con uso de voseo (vos en lugar de tú/usted).

**Características:**
- Uso de "voseo" argentino: "Seleccioná" en lugar de "Seleccione"
- Adaptaciones locales para Argentina
- Completamente traducido

### es.po - Español Genérico
Traducción al español estándar/internacional.

**Características:**
- Uso de "usted" formal: "Seleccione"
- Español neutro para todos los países hispanohablantes
- Completamente traducido

### intercompany_payment_journal_entry.pot - Plantilla de Traducción
Archivo plantilla (POT) para crear nuevas traducciones.

**Uso:**
1. Copiar el archivo .pot a un nuevo archivo .po con el código de idioma deseado
2. Traducir los textos en el nuevo archivo
3. Guardar y cargar en Odoo

## Cómo Activar las Traducciones en Odoo

### Método 1: Cargar Idioma (Recomendado)

1. **Activar el idioma en Odoo:**
   - Ir a **Configuración → Traducciones → Cargar un idioma**
   - Seleccionar **Español (AR) / Spanish (AR)**
   - Hacer clic en **Cargar**

2. **Actualizar traducciones del módulo:**
   - Ir a **Configuración → Traducciones → Importar/Exportar → Importar Traducción**
   - Seleccionar el archivo `es_AR.po`
   - Hacer clic en **Importar**

3. **Cambiar idioma del usuario:**
   - Ir a **Configuración → Usuarios → [Tu Usuario]**
   - En el campo **Idioma**, seleccionar **Español (AR) / Spanish (AR)**
   - Guardar

### Método 2: Actualización Automática (Desarrollo)

Si estás en modo desarrollo, Odoo cargará automáticamente las traducciones al instalar o actualizar el módulo:

```bash
# Actualizar el módulo
odoo-bin -u intercompany_payment_journal_entry -d tu_base_de_datos
```

### Método 3: Desde la Interfaz de Odoo

1. Activar **Modo Desarrollador**
2. Ir a **Configuración → Técnico → Traducciones → Términos Traducidos**
3. Buscar los términos del módulo `intercompany_payment_journal_entry`
4. Editar manualmente las traducciones si es necesario

## Verificar las Traducciones

Para verificar que las traducciones están activas:

1. Cambiar el idioma del usuario a **Español (AR)**
2. Ir a **Configuración → Contabilidad → Configuración**
3. Buscar la sección **"Pagos Intercompañía"**
4. Verificar que los textos estén en español argentino (ej: "Seleccioná" en lugar de "Seleccione")

## Diferencias entre es.po y es_AR.po

| Texto Original | es.po (Español) | es_AR.po (Argentino) |
|----------------|-----------------|----------------------|
| "Select the journal..." | "Seleccione el diario..." | "Seleccioná el diario..." |
| "Please, configure..." | "Por favor, configure..." | "Por favor, configurá..." |

## Crear Nuevas Traducciones

Para crear traducciones a otros idiomas:

1. **Copiar la plantilla:**
   ```bash
   cp intercompany_payment_journal_entry.pot en_US.po
   ```

2. **Editar el archivo:**
   - Cambiar el header con la información del idioma
   - Traducir todos los `msgstr ""`

3. **Ejemplo de header para inglés:**
   ```
   "Language: en_US\n"
   "Language-Team: English\n"
   ```

4. **Importar en Odoo** siguiendo el Método 1 descrito arriba

## Idiomas Soportados Actualmente

- ✅ **es** - Español (Genérico)
- ✅ **es_AR** - Español de Argentina

## Contribuir con Traducciones

Si deseas contribuir con traducciones a otros idiomas:

1. Usa el archivo `.pot` como base
2. Crea un nuevo archivo `.po` con el código de idioma apropiado
3. Traduce todos los términos
4. Prueba la traducción en Odoo
5. Envía el archivo traducido

## Códigos de Idioma Comunes

- `en_US` - Inglés (Estados Unidos)
- `es` - Español (Genérico)
- `es_AR` - Español (Argentina)
- `es_MX` - Español (México)
- `es_ES` - Español (España)
- `pt_BR` - Portugués (Brasil)
- `fr_FR` - Francés (Francia)

## Notas Técnicas

- Los archivos `.po` deben estar en codificación **UTF-8**
- Odoo carga automáticamente las traducciones desde la carpeta `i18n/`
- No es necesario declarar los archivos de traducción en `__manifest__.py`
- Las traducciones se aplican automáticamente según el idioma del usuario

## Solución de Problemas

### Las traducciones no aparecen

1. Verificar que el idioma esté cargado en Odoo
2. Verificar que el usuario tenga el idioma correcto configurado
3. Actualizar el módulo: `odoo-bin -u intercompany_payment_journal_entry`
4. Limpiar la caché del navegador

### Algunos textos no están traducidos

1. Verificar que el término esté en el archivo `.po`
2. Verificar que el `msgstr` no esté vacío
3. Reimportar la traducción desde Configuración → Traducciones

### Errores al importar traducciones

1. Verificar que el archivo esté en formato UTF-8
2. Verificar que no haya errores de sintaxis en el archivo `.po`
3. Verificar que el código de idioma sea correcto
