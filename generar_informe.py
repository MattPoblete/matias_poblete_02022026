#!/usr/bin/env python3
"""Genera el informe Word para la tarea Semana 6 - Mi Administración."""

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

doc = Document()

# ── Estilos globales ──
style = doc.styles['Normal']
style.font.name = 'Arial'
style.font.size = Pt(12)
style.paragraph_format.line_spacing = 1.5
style.paragraph_format.space_after = Pt(6)

VERDE_OSCURO = RGBColor(0x1B, 0x5E, 0x20)
VERDE_MEDIO = RGBColor(0x2E, 0x7D, 0x32)
GRIS = RGBColor(0x42, 0x42, 0x42)


def set_cell_shading(cell, color_hex):
    """Aplica color de fondo a una celda de tabla."""
    shading = OxmlElement('w:shd')
    shading.set(qn('w:fill'), color_hex)
    shading.set(qn('w:val'), 'clear')
    cell._tc.get_or_add_tcPr().append(shading)


def add_heading_green(text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = VERDE_OSCURO
    return h


def add_code_block(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.font.name = 'Courier New'
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    return p


def add_table_with_header(headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Light Grid Accent 1'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Header
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for paragraph in cell.paragraphs:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in paragraph.runs:
                run.bold = True
                run.font.size = Pt(10)
        set_cell_shading(cell, '2E7D32')
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    # Rows
    for r_idx, row_data in enumerate(rows):
        for c_idx, val in enumerate(row_data):
            cell = table.rows[r_idx + 1].cells[c_idx]
            cell.text = val
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(10)
    doc.add_paragraph()
    return table


# ════════════════════════════════════════════════
# PORTADA
# ════════════════════════════════════════════════
for _ in range(4):
    doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('INSTITUTO PROFESIONAL IACC')
run.bold = True
run.font.size = Pt(18)
run.font.color.rgb = VERDE_OSCURO

doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('Herramientas de Programación Móvil')
run.font.size = Pt(16)
run.font.color.rgb = VERDE_MEDIO

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('HERPM1305_DES')
run.font.size = Pt(12)
run.font.color.rgb = GRIS

doc.add_paragraph()
doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('Tarea Semana 6')
run.bold = True
run.font.size = Pt(22)
run.font.color.rgb = VERDE_OSCURO

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('Persistencia de datos con SQLite y ContentProvider\nen aplicación Android para control de visitas')
run.font.size = Pt(14)
run.font.color.rgb = GRIS

for _ in range(4):
    doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('Matías Poblete')
run.font.size = Pt(14)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('02 de febrero de 2026')
run.font.size = Pt(12)
run.font.color.rgb = GRIS

doc.add_page_break()

# ════════════════════════════════════════════════
# ÍNDICE
# ════════════════════════════════════════════════
add_heading_green('Índice', level=1)

indice = [
    ('1.', 'Introducción'),
    ('2.', 'Desarrollo'),
    ('2.1.', 'Pregunta 1: Elementos del manejo de datos — SQLite vs. Realm'),
    ('2.2.', 'Pregunta 2: Gestor de base de datos SQLite implementado'),
    ('2.3.', 'Pregunta 3: Construcción del proveedor de contenidos (ContentProvider)'),
    ('3.', 'Estructura del proyecto'),
    ('4.', 'Evidencias de funcionamiento'),
    ('5.', 'Conclusión'),
    ('6.', 'Referencias bibliográficas'),
]

for num, titulo in indice:
    p = doc.add_paragraph()
    run = p.add_run(f'{num} {titulo}')
    if not '.' in num[:-1]:  # top level
        run.bold = True
    run.font.size = Pt(11)

doc.add_page_break()

# ════════════════════════════════════════════════
# 1. INTRODUCCIÓN
# ════════════════════════════════════════════════
add_heading_green('1. Introducción', level=1)

doc.add_paragraph(
    'El presente informe describe el desarrollo de una aplicación móvil Android, denominada '
    '«Mi Administración», orientada al control y registro de visitas en edificios y condominios. '
    'La aplicación fue construida utilizando el lenguaje Kotlin y se enfoca en la implementación '
    'de persistencia de datos mediante SQLite, el sistema de gestión de bases de datos relacional '
    'integrado de forma nativa en el sistema operativo Android (Desarrolladores de Android, 2023a).'
)

doc.add_paragraph(
    'Adicionalmente, se implementó un proveedor de contenidos (ContentProvider) que permite '
    'compartir los datos de las visitas registradas con otras aplicaciones del dispositivo, '
    'cumpliendo con el mecanismo estándar de comunicación entre aplicaciones que define el '
    'framework Android (Desarrolladores de Android, 2023b).'
)

doc.add_paragraph(
    'A lo largo de este documento se abordan las tres preguntas planteadas en la tarea: '
    'la justificación de la elección de SQLite frente a Realm como motor de persistencia, '
    'la descripción técnica del gestor de base de datos implementado y los pasos detallados '
    'para la construcción del ContentProvider. Todo ello se complementa con evidencias de '
    'funcionamiento de la aplicación y referencias bibliográficas en formato APA.'
)

doc.add_page_break()

# ════════════════════════════════════════════════
# 2. DESARROLLO
# ════════════════════════════════════════════════
add_heading_green('2. Desarrollo', level=1)

# ── PREGUNTA 1 ──
add_heading_green('2.1. Pregunta 1: Elementos del manejo de datos — SQLite vs. Realm', level=2)

doc.add_paragraph(
    '¿Qué elementos del manejo de datos utilizarías para generar la persistencia de datos '
    'solicitada? Justifica tu elección con enfoque en el uso de las bases de datos SQLite '
    'y/o Realm según corresponda.'
).runs[0].italic = True

doc.add_paragraph()

doc.add_paragraph(
    'Para lograr la persistencia de datos en la aplicación «Mi Administración», se optó por '
    'utilizar SQLite como motor de base de datos. Esta decisión se fundamenta en múltiples '
    'factores técnicos y de contexto que se detallan a continuación.'
)

add_heading_green('2.1.1. SQLite como motor de persistencia', level=3)

doc.add_paragraph(
    'SQLite es un sistema de gestión de bases de datos relacional (RDBMS) que se encuentra '
    'integrado de forma nativa en el sistema operativo Android. Según la documentación oficial, '
    '«las API que necesitas para usar una base de datos en Android están disponibles en el '
    'paquete android.database.sqlite» (Desarrolladores de Android, 2023a). Esto significa que '
    'no requiere dependencias externas ni configuraciones adicionales en el archivo build.gradle, '
    'lo que simplifica el proceso de desarrollo y reduce el tamaño de la aplicación.'
)

doc.add_paragraph(
    'Los elementos principales del manejo de datos con SQLite en Android son los siguientes:'
)

elementos = [
    ('SQLiteOpenHelper', 'Clase abstracta que gestiona la creación y actualización del esquema '
     'de la base de datos. Implementa los métodos onCreate() para definir las tablas iniciales '
     'y onUpgrade() para manejar migraciones entre versiones (IACC, 2023).'),
    ('SQLiteDatabase', 'Clase que provee los métodos para ejecutar operaciones CRUD directamente '
     'sobre la base de datos: insert(), query(), update() y delete(). También permite ejecutar '
     'sentencias SQL arbitrarias mediante execSQL().'),
    ('ContentValues', 'Estructura de datos clave-valor utilizada para insertar y actualizar '
     'registros de forma segura, evitando la inyección SQL al parametrizar los valores '
     '(Moreno, 2021).'),
    ('Cursor', 'Objeto que permite recorrer los resultados de una consulta fila por fila, '
     'accediendo a cada columna mediante métodos tipados como getString(), getLong(), entre otros.'),
    ('Patrón Repository', 'Capa de abstracción que encapsula las operaciones de acceso a datos, '
     'desacoplando la lógica de negocio de la implementación específica de la base de datos '
     '(IACC, 2023).'),
]

for nombre, desc in elementos:
    p = doc.add_paragraph()
    run = p.add_run(f'{nombre}: ')
    run.bold = True
    run.font.size = Pt(11)
    run2 = p.add_run(desc)
    run2.font.size = Pt(11)

add_heading_green('2.1.2. Realm como alternativa', level=3)

doc.add_paragraph(
    'Realm es una base de datos no relacional orientada a objetos que también puede utilizarse '
    'en Android. A diferencia de SQLite, Realm no forma parte del SDK nativo de Android y requiere '
    'la instalación de dependencias externas mediante el archivo build.gradle. Según MongoDB (2023), '
    'la configuración de Realm implica agregar el plugin io.realm.kotlin en el sistema de '
    'compilación y la dependencia de la librería Realm Kotlin SDK.'
)

doc.add_paragraph(
    'Realm utiliza un modelo de datos basado en objetos donde las entidades extienden de '
    'RealmObject, eliminando la necesidad de mapeo objeto-relacional. No utiliza lenguaje SQL, '
    'sino una API propia para realizar consultas y transacciones (IACC, 2023).'
)

add_heading_green('2.1.3. Tabla comparativa SQLite vs. Realm', level=3)

add_table_with_header(
    ['Criterio', 'SQLite', 'Realm'],
    [
        ['Tipo de base de datos', 'Relacional (SQL)', 'No relacional (objetos)'],
        ['Integración nativa', 'Sí, incluida en Android SDK', 'No, requiere dependencias externas'],
        ['Lenguaje de consulta', 'SQL estándar', 'API propia de Realm'],
        ['Clase base', 'SQLiteOpenHelper', 'RealmObject'],
        ['Soporte ContentProvider', 'Directo (retorna Cursor)', 'Requiere adaptación'],
        ['Curva de aprendizaje', 'Moderada (requiere SQL)', 'Baja (orientada a objetos)'],
        ['Tamaño de la app', 'Sin impacto (nativo)', 'Incrementa por dependencias'],
        ['Comunidad y documentación', 'Amplia (documentación oficial)', 'Moderada'],
    ]
)

p = doc.add_paragraph()
run = p.add_run('Tabla 1. ')
run.italic = True
run.font.size = Pt(10)
run2 = p.add_run('Comparación entre SQLite y Realm como motores de persistencia en Android. '
                  'Elaboración propia con base en IACC (2023) y Desarrolladores de Android (2023a).')
run2.italic = True
run2.font.size = Pt(10)

add_heading_green('2.1.4. Justificación de la elección', level=3)

doc.add_paragraph(
    'Se eligió SQLite para la aplicación «Mi Administración» por las siguientes razones:'
)

justificaciones = [
    'Es nativo en Android: no agrega dependencias externas ni incrementa el tamaño del APK.',
    'Los datos de visitas tienen una estructura relacional bien definida (tabla con columnas '
    'tipadas), lo cual se ajusta al modelo relacional de SQLite.',
    'El ContentProvider de Android trabaja naturalmente con objetos Cursor, que son el formato '
    'de retorno estándar de las consultas SQLite. Usar Realm requeriría una capa de adaptación '
    'adicional para convertir los resultados al formato que espera el ContentProvider.',
    'Es el motor de persistencia recomendado en los contenidos de la semana 6 del curso '
    '(IACC, 2023) y cuenta con amplia documentación oficial.',
    'La aplicación requiere operaciones CRUD sencillas que SQLite maneja de forma eficiente '
    'con las clases ContentValues, SQLiteDatabase y Cursor.',
]

for j in justificaciones:
    doc.add_paragraph(j, style='List Bullet')

doc.add_page_break()

# ── PREGUNTA 2 ──
add_heading_green('2.2. Pregunta 2: Gestor de base de datos SQLite implementado', level=2)

doc.add_paragraph(
    'Utiliza un gestor de base de datos de acuerdo con los requerimientos planteados y '
    'describe su funcionamiento en la aplicación desarrollada.'
).runs[0].italic = True

doc.add_paragraph()

doc.add_paragraph(
    'La implementación del gestor de base de datos SQLite en la aplicación «Mi Administración» '
    'se organiza en tres componentes principales dentro del paquete com.miadministracion.visitapp: '
    'la entidad de datos (Visita), el helper de la base de datos (DatabaseHelper) y el '
    'repositorio de acceso a datos (VisitaRepository).'
)

add_heading_green('2.2.1. Entidad de datos: Visita.kt', level=3)

doc.add_paragraph(
    'Se definió una data class en Kotlin que representa el modelo de datos de una visita. '
    'Esta clase encapsula todos los campos requeridos por la tarea:'
)

add_code_block(
    'data class Visita(\n'
    '    val id: Long = 0,\n'
    '    val rut: String,\n'
    '    val nombre: String,\n'
    '    val apellido: String,\n'
    '    val fechaHoraIngreso: String,\n'
    '    val departamentoDestino: String,\n'
    '    val fechaHoraSalida: String? = null\n'
    ')'
)

doc.add_paragraph(
    'El campo fechaHoraSalida es nullable (String?) porque al momento de registrar la visita '
    'aún no se conoce la hora de salida. Se utiliza el tipo String para almacenar las fechas '
    'en formato "dd/MM/yyyy HH:mm", lo cual facilita su visualización directa en la interfaz.'
)

add_heading_green('2.2.2. DatabaseHelper: creación y gestión del esquema', level=3)

doc.add_paragraph(
    'La clase DatabaseHelper extiende de SQLiteOpenHelper, que es la clase abstracta provista '
    'por el SDK de Android para gestionar la creación y actualización de bases de datos SQLite '
    '(Desarrolladores de Android, 2023a). Esta clase implementa dos métodos obligatorios:'
)

metodos_helper = [
    ('onCreate(db: SQLiteDatabase)', 'Se ejecuta automáticamente cuando la base de datos se '
     'crea por primera vez. En este método se ejecuta la sentencia SQL CREATE TABLE que define '
     'la estructura de la tabla "visitas".'),
    ('onUpgrade(db: SQLiteDatabase, oldVersion, newVersion)', 'Se ejecuta cuando se incrementa '
     'la versión de la base de datos (DATABASE_VERSION). Permite realizar migraciones del esquema. '
     'En la implementación actual, se elimina la tabla existente y se recrea.'),
]

for nombre, desc in metodos_helper:
    p = doc.add_paragraph()
    run = p.add_run(f'{nombre}: ')
    run.bold = True
    run.font.size = Pt(11)
    run2 = p.add_run(desc)
    run2.font.size = Pt(11)

doc.add_paragraph(
    'La sentencia SQL utilizada para crear la tabla es la siguiente:'
)

add_code_block(
    'CREATE TABLE visitas (\n'
    '    _id INTEGER PRIMARY KEY AUTOINCREMENT,\n'
    '    rut TEXT NOT NULL,\n'
    '    nombre TEXT NOT NULL,\n'
    '    apellido TEXT NOT NULL,\n'
    '    fecha_hora_ingreso TEXT NOT NULL,\n'
    '    departamento_destino TEXT NOT NULL,\n'
    '    fecha_hora_salida TEXT\n'
    ')'
)

doc.add_paragraph(
    'Se utiliza el nombre de columna _id (con guion bajo) siguiendo la convención de Android '
    'para que sea compatible con los adaptadores de Cursor y el ContentProvider '
    '(Desarrolladores de Android, 2023b). La columna fecha_hora_salida no tiene la restricción '
    'NOT NULL porque su valor se registra posteriormente.'
)

add_heading_green('2.2.3. Estructura de la tabla', level=3)

add_table_with_header(
    ['Columna', 'Tipo', 'Restricción', 'Descripción'],
    [
        ['_id', 'INTEGER', 'PRIMARY KEY AUTOINCREMENT', 'Identificador único autoincremental'],
        ['rut', 'TEXT', 'NOT NULL', 'RUT del visitante'],
        ['nombre', 'TEXT', 'NOT NULL', 'Nombre del visitante'],
        ['apellido', 'TEXT', 'NOT NULL', 'Apellido del visitante'],
        ['fecha_hora_ingreso', 'TEXT', 'NOT NULL', 'Fecha y hora de ingreso'],
        ['departamento_destino', 'TEXT', 'NOT NULL', 'Departamento o casa destino'],
        ['fecha_hora_salida', 'TEXT', '(nullable)', 'Fecha y hora de salida'],
    ]
)

p = doc.add_paragraph()
run = p.add_run('Tabla 2. ')
run.italic = True
run.font.size = Pt(10)
run2 = p.add_run('Estructura de la tabla "visitas" en la base de datos SQLite. Elaboración propia.')
run2.italic = True
run2.font.size = Pt(10)

add_heading_green('2.2.4. VisitaRepository: operaciones CRUD', level=3)

doc.add_paragraph(
    'El patrón Repository se implementa en la clase VisitaRepository, que encapsula todas las '
    'operaciones de acceso a la base de datos. Según IACC (2023), este patrón permite '
    '«abstraer la fuente de datos de la lógica de la aplicación», facilitando el mantenimiento '
    'y las pruebas del código. Las operaciones implementadas son:'
)

operaciones = [
    ('insertar(visita: Visita): Long', 'Inserta un nuevo registro de visita utilizando '
     'ContentValues para mapear los campos del objeto Visita a las columnas de la tabla. '
     'Retorna el ID generado por AUTOINCREMENT o -1 en caso de error.'),
    ('obtenerTodas(): List<Visita>', 'Consulta todos los registros de la tabla ordenados '
     'por fecha de ingreso descendente. Utiliza un Cursor para recorrer los resultados '
     'y construir objetos Visita.'),
    ('actualizarSalida(id: Long, fechaHoraSalida: String): Int', 'Actualiza la columna '
     'fecha_hora_salida de un registro específico identificado por su ID. Retorna el número '
     'de filas afectadas.'),
    ('eliminar(id: Long): Int', 'Elimina un registro de la tabla mediante su ID. Retorna '
     'el número de filas eliminadas.'),
]

for nombre, desc in operaciones:
    p = doc.add_paragraph()
    run = p.add_run(f'{nombre}\n')
    run.bold = True
    run.font.size = Pt(10)
    run.font.name = 'Courier New'
    run2 = p.add_run(desc)
    run2.font.size = Pt(11)

doc.add_paragraph(
    'Todas las operaciones incluyen bloques try-catch para el manejo de excepciones y '
    'registros de Log (Log.i, Log.d, Log.e) para facilitar la depuración. En caso de error, '
    'se registra el mensaje en el log del sistema y se retorna un valor indicativo de fallo '
    '(Moreno, 2021).'
)

doc.add_page_break()

# ── PREGUNTA 3 ──
add_heading_green('2.3. Pregunta 3: Construcción del proveedor de contenidos (ContentProvider)', level=2)

doc.add_paragraph(
    'Construye el proveedor de contenidos de acuerdo con los requerimientos planteados y '
    'describe los pasos para su construcción.'
).runs[0].italic = True

doc.add_paragraph()

doc.add_paragraph(
    'El ContentProvider es el mecanismo estándar que define Android para compartir datos entre '
    'aplicaciones de forma segura y estructurada. Según la documentación oficial, «los proveedores '
    'de contenido administran el acceso a un repositorio central de datos» y «son la interfaz '
    'estándar que conecta los datos de un proceso con el código que se ejecuta en otro proceso» '
    '(Desarrolladores de Android, 2023b).'
)

doc.add_paragraph(
    'A continuación se describen los pasos seguidos para construir el VisitaContentProvider '
    'en la aplicación «Mi Administración».'
)

add_heading_green('Paso 1: Definir la autoridad y la URI de contenido', level=3)

doc.add_paragraph(
    'El primer paso consiste en definir la autoridad (authority), que es un identificador '
    'único que permite a otras aplicaciones localizar el ContentProvider. En la aplicación '
    'se definió como:'
)

add_code_block('const val AUTHORITY = "com.miadministracion.visitapp.provider"')

doc.add_paragraph(
    'A partir de esta autoridad, se construye la URI de contenido base que las aplicaciones '
    'externas utilizarán para acceder a los datos:'
)

add_code_block(
    'val CONTENT_URI: Uri = Uri.parse("content://$AUTHORITY/visitas")\n'
    '// Resultado: content://com.miadministracion.visitapp.provider/visitas'
)

add_heading_green('Paso 2: Configurar el UriMatcher', level=3)

doc.add_paragraph(
    'El UriMatcher es un componente que permite al ContentProvider distinguir entre diferentes '
    'tipos de solicitudes según la URI recibida. Se configuraron dos patrones:'
)

add_table_with_header(
    ['URI', 'Código', 'Tipo MIME', 'Descripción'],
    [
        ['content://.../visitas', '1 (VISITAS)',
         'vnd.android.cursor.dir/vnd...visitas', 'Colección completa de visitas'],
        ['content://.../visitas/#', '2 (VISITA_ID)',
         'vnd.android.cursor.item/vnd...visitas', 'Visita individual por ID'],
    ]
)

p = doc.add_paragraph()
run = p.add_run('Tabla 3. ')
run.italic = True
run.font.size = Pt(10)
run2 = p.add_run('Configuración del UriMatcher con los patrones de URI soportados. Elaboración propia.')
run2.italic = True
run2.font.size = Pt(10)

doc.add_paragraph(
    'El código de configuración utiliza el método addURI() para registrar cada patrón. '
    'El símbolo # actúa como comodín numérico que representa el ID de un registro específico.'
)

add_code_block(
    'private val uriMatcher = UriMatcher(UriMatcher.NO_MATCH).apply {\n'
    '    addURI(AUTHORITY, "visitas", VISITAS)        // código 1\n'
    '    addURI(AUTHORITY, "visitas/#", VISITA_ID)    // código 2\n'
    '}'
)

add_heading_green('Paso 3: Extender la clase ContentProvider e implementar los 6 métodos abstractos', level=3)

doc.add_paragraph(
    'La clase VisitaContentProvider extiende de ContentProvider y debe implementar los seis '
    'métodos abstractos que define la clase base (Desarrolladores de Android, 2023b):'
)

metodos_cp = [
    ('onCreate()', 'Se invoca al inicializar el ContentProvider. Se utiliza para crear la '
     'instancia de DatabaseHelper que proporcionará acceso a la base de datos SQLite.'),
    ('query()', 'Realiza consultas SELECT sobre la tabla de visitas. Utiliza el UriMatcher '
     'para determinar si la consulta es sobre la colección completa (VISITAS) o sobre un '
     'registro individual (VISITA_ID). Retorna un Cursor con los resultados.'),
    ('getType()', 'Retorna el tipo MIME correspondiente a la URI solicitada. Para la colección '
     'retorna vnd.android.cursor.dir/... y para un item individual retorna '
     'vnd.android.cursor.item/..., siguiendo la convención de Android.'),
    ('insert()', 'Inserta un nuevo registro en la tabla de visitas. Valida que la URI '
     'corresponda a la colección (no permite insertar en una URI individual). Retorna la '
     'URI del nuevo registro con el ID generado usando ContentUris.withAppendedId().'),
    ('update()', 'Actualiza registros existentes. Soporta tanto la actualización de múltiples '
     'registros (URI de colección con cláusula WHERE) como de un registro individual '
     '(URI con ID específico).'),
    ('delete()', 'Elimina registros de la tabla. Al igual que update(), soporta eliminación '
     'masiva y por ID individual.'),
]

for nombre, desc in metodos_cp:
    p = doc.add_paragraph()
    run = p.add_run(f'{nombre}: ')
    run.bold = True
    run.font.size = Pt(11)
    run2 = p.add_run(desc)
    run2.font.size = Pt(11)

doc.add_paragraph(
    'Cada método que modifica datos (insert, update, delete) invoca '
    'contentResolver?.notifyChange(uri, null) para notificar a los observadores registrados '
    'que los datos han cambiado, permitiendo que la interfaz se actualice automáticamente '
    '(Desarrolladores de Android, 2023b).'
)

add_heading_green('Paso 4: Declarar el ContentProvider en el AndroidManifest.xml', level=3)

doc.add_paragraph(
    'Para que el sistema Android reconozca el ContentProvider, es necesario declararlo dentro '
    'del elemento <application> del archivo AndroidManifest.xml:'
)

add_code_block(
    '<provider\n'
    '    android:name=".provider.VisitaContentProvider"\n'
    '    android:authorities="com.miadministracion.visitapp.provider"\n'
    '    android:exported="true" />'
)

doc.add_paragraph(
    'El atributo android:authorities debe coincidir exactamente con la constante AUTHORITY '
    'definida en la clase. El atributo android:exported="true" indica que el ContentProvider '
    'es accesible por otras aplicaciones del dispositivo, cumpliendo con el requerimiento '
    'de compartir datos de visitantes con otras aplicaciones.'
)

add_heading_green('Paso 5: Utilización del ContentProvider', level=3)

doc.add_paragraph(
    'Una vez construido y declarado, el ContentProvider queda disponible para que cualquier '
    'aplicación del dispositivo consulte, inserte, actualice o elimine datos de visitas '
    'mediante la URI de contenido. Internamente, la propia aplicación utiliza el '
    'VisitaRepository para acceder a la base de datos de forma directa, mientras que '
    'aplicaciones externas pueden acceder a los mismos datos a través del ContentProvider '
    'utilizando el ContentResolver del contexto y la URI '
    'content://com.miadministracion.visitapp.provider/visitas.'
)

doc.add_page_break()

# ════════════════════════════════════════════════
# 3. ESTRUCTURA DEL PROYECTO
# ════════════════════════════════════════════════
add_heading_green('3. Estructura del proyecto', level=1)

doc.add_paragraph(
    'La aplicación sigue una organización por capas dentro del paquete '
    'com.miadministracion.visitapp, separando las responsabilidades en paquetes específicos:'
)

add_table_with_header(
    ['Archivo', 'Paquete/Ubicación', 'Responsabilidad'],
    [
        ['Visita.kt', 'entities/', 'Data class que modela los datos de una visita'],
        ['DatabaseHelper.kt', 'database/', 'Creación y gestión del esquema SQLite'],
        ['VisitaRepository.kt', 'database/', 'Operaciones CRUD sobre la tabla de visitas'],
        ['VisitaContentProvider.kt', 'provider/', 'Proveedor de contenidos para compartir datos'],
        ['VisitaAdapter.kt', 'adapters/', 'Adaptador con patrón ViewHolder para el ListView'],
        ['MainActivity.kt', '(raíz)', 'Pantalla principal con lista de visitas y botones de acción'],
        ['RegistrarVisitaActivity.kt', '(raíz)', 'Formulario de registro con validaciones'],
        ['activity_main.xml', 'res/layout/', 'Layout principal con ListView y FAB'],
        ['activity_registrar_visita.xml', 'res/layout/', 'Layout del formulario de registro'],
        ['item_visita.xml', 'res/layout/', 'Layout de cada item en la lista de visitas'],
        ['context_menu_visita.xml', 'res/menu/', 'Menú contextual (salida, compartir, eliminar)'],
        ['AndroidManifest.xml', 'src/main/', 'Declaración de Activities y ContentProvider'],
    ]
)

p = doc.add_paragraph()
run = p.add_run('Tabla 4. ')
run.italic = True
run.font.size = Pt(10)
run2 = p.add_run('Archivos principales del proyecto y sus responsabilidades. Elaboración propia.')
run2.italic = True
run2.font.size = Pt(10)

doc.add_page_break()

# ════════════════════════════════════════════════
# 4. EVIDENCIAS
# ════════════════════════════════════════════════
add_heading_green('4. Evidencias de funcionamiento', level=1)

doc.add_paragraph(
    'A continuación se presentan las evidencias del funcionamiento de la aplicación. '
    'En cada caso se incluye una descripción técnica de lo que se observa en la captura '
    'de pantalla.'
)

evidencias = [
    ('Evidencia 1: Pantalla principal sin visitas registradas',
     'Al iniciar la aplicación por primera vez, se muestra la pantalla principal con el '
     'mensaje «No hay visitas registradas» en el centro. En la esquina inferior derecha '
     'se ubica el FloatingActionButton (FAB) que permite navegar al formulario de registro. '
     'La ActionBar muestra el nombre de la aplicación con el tema verde oscuro configurado.'),

    ('Evidencia 2: Formulario de registro con validaciones',
     'Al presionar el FAB, se abre RegistrarVisitaActivity con cuatro campos de texto '
     '(TextInputLayout con TextInputEditText): RUT del visitante, Nombre, Apellido y '
     'Departamento destino. Si se intenta registrar con campos vacíos, se muestran mensajes '
     'de error en color rojo bajo cada campo incompleto. La ActionBar incluye botón de '
     'navegación hacia atrás (parentActivityName configurado en AndroidManifest.xml).'),

    ('Evidencia 3: Diálogo de confirmación al registrar visita',
     'Al completar todos los campos y presionar «Registrar Visita», se muestra un AlertDialog '
     'con el título «Confirmar registro» que presenta un resumen de los datos ingresados '
     '(RUT, nombre completo y departamento). El usuario puede confirmar o cancelar la operación. '
     'Al confirmar, se ejecuta VisitaRepository.insertar() que utiliza ContentValues para '
     'insertar el registro en la tabla SQLite.'),

    ('Evidencia 4: Lista de visitas con botones de acción',
     'Tras registrar una visita, se retorna a MainActivity donde la lista se recarga '
     'automáticamente en el método onResume(). Cada item del ListView muestra: RUT (negrita), '
     'nombre completo, departamento destino, fecha/hora de ingreso con etiqueta y estado '
     '(«En edificio» en verde). A la derecha de cada item se muestran tres botones de acción: '
     'registrar salida (ícono reloj), compartir (ícono compartir) y eliminar (ícono papelera).'),

    ('Evidencia 5: Registro de salida',
     'Al presionar el botón de reloj en un item con estado «En edificio», se registra '
     'automáticamente la fecha y hora de salida actual mediante VisitaRepository.actualizarSalida(). '
     'El estado cambia de «En edificio» (verde) a «Salida: dd/MM/yyyy HH:mm» (gris). '
     'El botón de salida se atenúa (alpha 0.3) y se desactiva para evitar registros duplicados.'),

    ('Evidencia 6: Compartir datos de visita',
     'Al presionar el botón de compartir, se crea un Intent con acción ACTION_SEND y tipo '
     '"text/plain" que incluye los datos de la visita formateados como texto. El sistema '
     'muestra el selector de aplicaciones (Intent.createChooser) permitiendo enviar la '
     'información a través de cualquier aplicación compatible (correo, mensajería, etc.). '
     'Esta funcionalidad demuestra la capacidad de compartir datos con otras aplicaciones.'),

    ('Evidencia 7: Eliminación con confirmación',
     'Al presionar el botón de papelera, se muestra un AlertDialog de confirmación con el '
     'mensaje «¿Está seguro de que desea eliminar esta visita?». Al confirmar, se ejecuta '
     'VisitaRepository.eliminar() y la lista se actualiza automáticamente. Se muestra un '
     'Toast con el mensaje «Visita eliminada».'),

    ('Evidencia 8: Persistencia de datos',
     'Al cerrar completamente la aplicación y volver a abrirla, los datos de las visitas '
     'registradas se mantienen intactos. Esto demuestra que la persistencia de datos con '
     'SQLite funciona correctamente, ya que la base de datos «visitas.db» se almacena en '
     'el almacenamiento interno de la aplicación y persiste entre ejecuciones.'),
]

for titulo, desc in evidencias:
    add_heading_green(titulo, level=3)
    doc.add_paragraph(desc)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run('[Insertar captura de pantalla aquí]')
    run.italic = True
    run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)
    run.font.size = Pt(10)
    doc.add_paragraph()

doc.add_page_break()

# ════════════════════════════════════════════════
# 5. CONCLUSIÓN
# ════════════════════════════════════════════════
add_heading_green('5. Conclusión', level=1)

doc.add_paragraph(
    'El desarrollo de la aplicación «Mi Administración» permitió aplicar de manera integral '
    'los conceptos de persistencia de datos y compartición de información estudiados en la '
    'semana 6 del curso. La implementación con SQLite demostró ser la elección adecuada para '
    'este contexto, dado que los datos de visitas presentan una estructura relacional clara y '
    'los componentes nativos de Android (SQLiteOpenHelper, ContentValues, Cursor) proporcionan '
    'todas las herramientas necesarias para las operaciones CRUD requeridas.'
)

doc.add_paragraph(
    'La construcción del ContentProvider siguiendo el patrón estándar de Android, con su '
    'autoridad, UriMatcher y los seis métodos abstractos implementados, permite que los datos '
    'de visitas estén disponibles para otras aplicaciones del dispositivo. Esto cumple con '
    'el requerimiento de compartir datos de visitantes y demuestra la comprensión del mecanismo '
    'de comunicación entre aplicaciones que provee el framework Android.'
)

doc.add_paragraph(
    'Finalmente, la organización del código en capas (entidades, base de datos, proveedor de '
    'contenidos, adaptadores y activities) refleja buenas prácticas de desarrollo que facilitan '
    'la legibilidad, mantenimiento y escalabilidad de la aplicación.'
)

doc.add_page_break()

# ════════════════════════════════════════════════
# 6. REFERENCIAS BIBLIOGRÁFICAS
# ════════════════════════════════════════════════
add_heading_green('6. Referencias bibliográficas', level=1)

referencias = [
    'Desarrolladores de Android. (2023a). Cómo guardar datos en una base de datos local '
    'con SQLite. https://developer.android.com/training/data-storage/sqlite?hl=es-419',

    'Desarrolladores de Android. (2023b). Proveedores de contenido. '
    'https://developer.android.com/guide/topics/providers/content-providers?hl=es-419',

    'IACC. (2023). Bases de datos SQLite, Realm e instalación. Herramientas de Programación '
    'Móvil, Semana 6.',

    'MongoDB. (2023). Realm Kotlin SDK — Install. '
    'https://www.mongodb.com/docs/realm/sdk/kotlin/install/',

    'Moreno, V. (2021). Persistencia. En Creación de aplicaciones con Android (pp. 111-123). '
    'RA-MA Editorial. https://elibro.net/es/lc/iacc/titulos/222661',
]

for ref in referencias:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1.27)
    p.paragraph_format.first_line_indent = Cm(-1.27)
    run = p.add_run(ref)
    run.font.size = Pt(11)

# ── Guardar ──
output_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    'matias_poblete_20260202_informe.docx'
)
doc.save(output_path)
print(f'Informe generado: {output_path}')
