# -*- coding: utf-8 -*-
"""
fix_matriz_12_escenarios.py
Reemplaza la tabla simplificada 'Rama formativa' (4 filas) con:
  1. Matriz completa S01-S12 (12 escenarios, uniforme en todos los contextos)
  2. Tabla resumen de presencialidad (4 ramas × 3 contextos)
Fuente: artifacts - copia/diagramas/06_matriz_12_escenarios.md
"""

from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

PATH = (
    r"C:\Users\USUARIO\Desktop\ProyectoAlcalcaldia"
    r"\integradav-smart-community-solution\MaterialTRL3"
    r"\JOIN_TRL3_Informe_Tecnico.docx"
)

# ─────────── helpers ───────────

def set_cell_bg(cell, hex_color):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)


def set_cell_width(cell, width_cm):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    # remove previous tcW if any
    for old in tcPr.findall(qn('w:tcW')):
        tcPr.remove(old)
    tcW = OxmlElement('w:tcW')
    twips = str(int(round(width_cm * 567)))   # 1 cm = 567 twips
    tcW.set(qn('w:w'), twips)
    tcW.set(qn('w:type'), 'dxa')
    tcPr.append(tcW)


def make_table(doc, headers, rows, col_widths=None, font_size=8.5):
    """Crea tabla estilo JOIN (header azul oscuro, filas alternadas)."""
    n = len(headers)
    tbl = doc.add_table(rows=1 + len(rows), cols=n)
    tbl.style = 'Table Grid'

    # header
    hdr = tbl.rows[0]
    for i, h in enumerate(headers):
        cell = hdr.cells[i]
        set_cell_bg(cell, '1F497D')
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        run.bold = True
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        run.font.size = Pt(font_size)
        run.font.name = 'Calibri'
        if col_widths:
            set_cell_width(cell, col_widths[i])

    # data rows
    for r_idx, row_data in enumerate(rows):
        row = tbl.rows[r_idx + 1]
        bg = 'DCE6F1' if r_idx % 2 == 0 else 'FFFFFF'
        for c_idx, text in enumerate(row_data):
            cell = row.cells[c_idx]
            set_cell_bg(cell, bg)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = p.add_run(str(text))
            run.font.size = Pt(font_size)
            run.font.name = 'Calibri'
            if col_widths:
                set_cell_width(cell, col_widths[c_idx])

    return tbl


def make_para(doc, text, size=10, bold=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = Pt(15)
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.font.name = 'Calibri'
    run.bold = bold
    return p


# ─────────── datos ───────────

# Fuente: 06_matriz_12_escenarios.md §3
ESCENARIOS_HEADERS = [
    'ID', 'Rama', 'Ctx',
    'Canal de entrega',
    'Tipo de evaluación',
    'Presencialidad',
    'Evidencia trazable',
    'Actor responsable principal',
    'Salida esperada',
]
# cm: total ≈ 16.5 cm (A4 portrait con márgenes estándar)
ESCENARIOS_WIDTHS = [0.7, 2.2, 0.6, 2.8, 2.5, 1.8, 2.4, 2.5, 3.0]

ESCENARIOS_ROWS = [
    ['S01', 'Alfabetización digital', 'A',
     'WhatsApp conversacional diario (IA-1 Tutor JAC)',
     'Cuestionario digital en PWA',
     'No',
     'Respuestas digitales en plataforma; tasa de completitud por módulo',
     'JAC (A) + Plataforma',
     'Competencias digitales básicas; participante habilitado para las demás ramas'],
    ['S02', 'Alfabetización digital', 'B',
     'WhatsApp conversacional (IA-1) + apoyo puntual JAC',
     'Cuestionario digital en PWA',
     'No',
     'Respuestas digitales + registro de apoyo JAC si aplica',
     'JAC (A) + Plataforma',
     'Igual que S01'],
    ['S03', 'Alfabetización digital', 'C',
     'WhatsApp en ventanas de señal + JAC como mediador presencial',
     'Cuestionario físico (papel) → OCR; o digital en ventanas',
     'No (JAC como puente, sin práctica formal de oficio)',
     'Cuestionario escaneado + score OCR + validación RAI si OCR < 0.85',
     'JAC (A) + Plataforma',
     'Igual que S01; acceso a demás ramas en ventanas de conectividad'],
    ['S04', 'Administrativa', 'A',
     'Plataforma PWA (online)',
     'Cuestionario digital + entregable organizativo aplicado (acta, reglamento, presupuesto)',
     'No',
     'Cuestionario digital + entregable en plataforma + firma digital RAI',
     'RAI (A) + Plataforma',
     'Certificación rama administrativa — Contexto A'],
    ['S05', 'Administrativa', 'B',
     'PWA (teoría) + sesión práctica presencial en sede aliada',
     'Cuestionario digital (teoría) + evaluación participación práctica grupal',
     'Sí — sesión práctica en sede aliada (CAFES / JAC)',
     'Cuestionario digital + acta sesión presencial firmada RAI',
     'JAC (movilización) + RAI (A)',
     'Certificación rama administrativa — Contexto B'],
    ['S06', 'Administrativa', 'C',
     'Descarga offline + cuestionario físico (OCR) + práctica presencial por movilización JAC',
     'Cuestionario físico (OCR) + evaluación práctica grupal',
     'Sí — movilización gestionada por JAC (alerta AL-mob-01)',
     'Cuestionario escaneado + acta práctica firmada RAI',
     'JAC (A) + RAI',
     'Certificación rama administrativa — Contexto C'],
    ['S07', 'Emprendimiento', 'A',
     'PWA online + IA-3 asistida en caracterización',
     'Cuestionario digital + entregable de iniciativa (propuesta de valor, costeo, modelo de negocio)',
     'No',
     'Cuestionario digital + ficha de iniciativa + entregables en plataforma',
     'RAI (A) + IA-3',
     'Iniciativa caracterizada con ficha activa y ruta de retos asignada'],
    ['S08', 'Emprendimiento', 'B',
     'PWA (teoría) + taller presencial de iniciativa en sede aliada',
     'Cuestionario digital + evaluación taller grupal',
     'Sí — taller de formulación de iniciativa en sede aliada',
     'Cuestionario digital + acta taller + ficha de iniciativa actualizada',
     'JAC (movilización) + RAI (A)',
     'Iniciativa caracterizada — Contexto B con práctica grupal'],
    ['S09', 'Emprendimiento', 'C',
     'Descarga offline + cuestionario físico + IA-3 en ventanas de señal',
     'Cuestionario físico (OCR) + entregable de iniciativa',
     'Sí — taller cuando movilización es factible (AL-mob-01)',
     'Cuestionario escaneado + ficha de iniciativa + acta taller',
     'JAC (A) + RAI',
     'Iniciativa caracterizada — Contexto C'],
    ['S10', 'Formación para el trabajo', 'A',
     'PWA online (teoría de oficio) + práctica presencial en taller CAFES/SENA',
     'Cuestionario digital (teoría) + evaluación práctica presencial por instructor',
     'Sí OBLIGATORIO — oficio requiere práctica presencial en todo contexto',
     'Cuestionario digital + evidencia práctica firmada RAI/instructor',
     'RAI (A) + JAC (agenda) + CAFES/SENA (instructor)',
     'Certificado de oficio — Contexto A; práctica completada'],
    ['S11', 'Formación para el trabajo', 'B',
     'PWA (teoría) + práctica presencial organizada en sede CAFES/SENA',
     'Cuestionario digital + evaluación presencial por instructor',
     'Sí OBLIGATORIO',
     'Cuestionario digital + acta práctica + certificado CAFES/SENA',
     'JAC (movilización) + RAI (A) + CAFES/SENA (instructor)',
     'Certificado de oficio — Contexto B'],
    ['S12', 'Formación para el trabajo', 'C',
     'Descarga offline (teoría) + cuestionario físico (OCR) + práctica presencial por movilización JAC',
     'Cuestionario físico (OCR) + evaluación presencial instructor',
     'Sí OBLIGATORIO — diferible máx. 1 ciclo si logística no es factible; 2.º ciclo → Mesa del Nodo decide contingencia',
     'Cuestionario escaneado + acta práctica + certificado CAFES/SENA',
     'JAC (A) + RAI + CAFES/SENA (instructor)',
     'Certificado de oficio — Contexto C; equivalente a S10 y S11'],
]

# Fuente: 06_matriz_12_escenarios.md §4
RESUMEN_HEADERS = [
    'Rama formativa',
    'Contexto A — conectividad completa',
    'Contexto B — conectividad híbrida',
    'Contexto C — sin conectividad estable',
]
RESUMEN_WIDTHS = [4.0, 4.0, 4.2, 4.3]

RESUMEN_ROWS = [
    ['Alfabetización digital',
     'No presencial',
     'No presencial',
     'No presencial (apoyo puntual JAC como puente)'],
    ['Administrativa',
     'No presencial',
     'Sí — práctica en sede aliada',
     'Sí — práctica con movilización JAC'],
    ['Emprendimiento',
     'No presencial',
     'Sí — taller de iniciativa en sede aliada',
     'Sí — taller cuando movilización es factible'],
    ['Formación para el trabajo',
     'Sí OBLIGATORIO — CAFES/SENA',
     'Sí OBLIGATORIO — CAFES/SENA',
     'Sí OBLIGATORIO (diferible máx. 1 ciclo)'],
]

# ─────────── main ───────────

doc = Document(PATH)

# 1. Localizar la tabla con header 'Rama formativa'
old_tbl = None
for tbl in doc.tables:
    if tbl.rows and tbl.rows[0].cells[0].text.strip() == 'Rama formativa':
        old_tbl = tbl
        break

if old_tbl is None:
    print("ERROR: No se encontró tabla con header 'Rama formativa'. Verifica el .docx.")
    exit(1)

body = doc.element.body
old_elem = old_tbl._element
body_children = list(body)
insert_idx = body_children.index(old_elem)
print(f"Tabla 'Rama formativa' encontrada en posición {insert_idx} del body.")

# 2. Crear nuevas tablas (se agregan al final del body temporalmente)
tbl_12   = make_table(doc, ESCENARIOS_HEADERS, ESCENARIOS_ROWS, ESCENARIOS_WIDTHS, font_size=7.5)
sep1     = make_para(doc, '')
intro    = make_para(doc,
    'La siguiente tabla resume la presencialidad requerida por rama formativa y contexto. '
    'La regla de no degradación del MPC garantiza que el participante de Contexto C obtiene '
    'el mismo certificado que el de Contexto A, con el mismo valor institucional.',
    size=10)
tbl_res  = make_table(doc, RESUMEN_HEADERS, RESUMEN_ROWS, RESUMEN_WIDTHS, font_size=9.0)
sep2     = make_para(doc, '')

# 3. Extraer esos elementos del final del body
for elem in [tbl_12._element, sep1._element, intro._element, tbl_res._element, sep2._element]:
    body.remove(elem)

# 4. Eliminar tabla antigua e insertar nuevas en su lugar
body.remove(old_elem)
for offset, elem in enumerate([tbl_12._element, sep1._element, intro._element, tbl_res._element, sep2._element]):
    body.insert(insert_idx + offset, elem)

doc.save(PATH)
print("Listo. Matriz S01-S12 actualizada en el .docx.")
print(f"Archivo guardado: {PATH}")
