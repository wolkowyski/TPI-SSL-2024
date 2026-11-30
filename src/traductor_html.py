"""Translation of an analyzed document to HTML, following section 4.1 of the assignment.

- Each company goes inside a <div> with a 1px gray border and 20px padding.
- Company name in <h1>, link as <a>, departments in <h2>, subdepartments in <h3>.
- Employees as a <ul> list with one <li> each.
- Projects as a table below their employee, one column per attribute.

The 2024 version wrote the HTML while the parser was reducing productions. This
one receives the finished tree, so the output keeps the document order.
"""
from html import escape

STYLE = """
  body { font-family: "Segoe UI", Roboto, Arial, sans-serif; background: #f3f4f6; color: #1f2937;
         margin: 0; padding: 32px; line-height: 1.45; }
  main { max-width: 960px; margin: 0 auto; }
  .empresa { background: #fff; margin-bottom: 28px; border-radius: 6px; }
  h1 { margin: 0 0 4px; font-size: 1.8rem; }
  h2 { margin: 24px 0 4px; padding-bottom: 4px; border-bottom: 2px solid #d1d5db; font-size: 1.35rem; }
  h3 { margin: 16px 0 6px; font-size: 1.1rem; color: #374151; }
  .datos, .jefe { color: #4b5563; margin: 4px 0; font-size: .95rem; }
  ul { padding-left: 22px; }
  li { margin: 10px 0; }
  .cargo { color: #4b5563; }
  .estado-inactivo { color: #b91c1c; font-size: .85rem; }
  table { border-collapse: collapse; margin: 6px 0 4px; font-size: .9rem; min-width: 60%; }
  th, td { border: 1px solid #9ca3af; padding: 4px 10px; text-align: left; }
  th { background: #e5e7eb; }
  .vacio { color: #6b7280; font-style: italic; }
  footer { color: #6b7280; font-size: .85rem; text-align: center; margin-top: 12px; word-break: break-all; }
"""


def _text(value):
    return escape(str(value)) if value is not None else ''


def format_date(iso):
    """'2024-03-25' -> '25/03/2024'."""
    if not iso:
        return ''
    year, month, day = iso.split('-')
    return f'{day}/{month}/{year}'


def format_money(amount):
    """1250.65 -> '$ 1.250,65' (Argentine format)."""
    whole, cents = f'{amount:,.2f}'.split('.')
    return f"$ {whole.replace(',', '.')},{cents}"


def _projects_table(projects):
    if not projects:
        return '<p class="vacio">Sin proyectos asignados.</p>'
    rows = [
        '<table>',
        '<tr><th>Nombre</th><th>Estado</th><th>Fecha de inicio</th><th>Fecha de fin</th></tr>',
    ]
    for project in projects:
        rows.append(
            f'<tr><td>{_text(project.get("nombre"))}</td>'
            f'<td>{_text(project.get("estado")) or "—"}</td>'
            f'<td>{format_date(project.get("fecha_inicio"))}</td>'
            f'<td>{format_date(project.get("fecha_fin")) or "—"}</td></tr>'
        )
    rows.append('</table>')
    return '\n'.join(rows)


def _employees(employees):
    if not employees:
        return '<p class="vacio">Sin empleados.</p>'
    items = ['<ul>']
    for emp in employees:
        details = [_text(emp.get('cargo'))]
        if emp.get('edad') is not None:
            details.append(f'{emp["edad"]} años')
        details.append(f'contratado el {format_date(emp.get("fecha_contratacion"))}')
        details.append(f'salario {format_money(emp.get("salario", 0))}')
        inactive = '' if emp.get('activo') else ' <span class="estado-inactivo">(inactivo)</span>'
        items.append(
            f'<li><strong>{_text(emp.get("nombre"))}</strong>{inactive}'
            f'<div class="cargo">{" · ".join(details)}</div>\n'
            f'{_projects_table(emp.get("proyectos"))}</li>'
        )
    items.append('</ul>')
    return '\n'.join(items)


def _company(company):
    parts = ['<div class="empresa" style="border: 1px solid gray; padding: 20px;">',
             f'<h1>{_text(company.get("nombre_empresa"))}</h1>']

    facts = [f'Fundada en {company.get("fundacion")}']
    address = company.get('direccion')
    if address:
        facts.append(', '.join(_text(address[k]) for k in ('calle', 'ciudad', 'pais') if address.get(k)))
    facts.append(f'Ingresos anuales: {format_money(company.get("ingresos_anuales", 0))}')
    facts.append('PyME' if company.get('pyme') else 'No es PyME')
    parts.append(f'<p class="datos">{" · ".join(facts)}</p>')

    if company.get('link'):
        link = _text(company['link'])
        parts.append(f'<p><a href="{link}" target="_blank" rel="noopener">{link}</a></p>')

    for dept in company.get('departamentos', []):
        parts.append(f'<h2>{_text(dept.get("nombre"))}</h2>')
        if dept.get('jefe'):
            parts.append(f'<p class="jefe">Jefe: {_text(dept["jefe"])}</p>')
        for sub in dept.get('subdepartamentos', []):
            parts.append(f'<h3>{_text(sub.get("nombre"))}</h3>')
            if sub.get('jefe'):
                parts.append(f'<p class="jefe">Jefe: {_text(sub["jefe"])}</p>')
            parts.append(_employees(sub.get('empleados')))
    parts.append('</div>')
    return '\n'.join(parts)


def to_html(document, title='Empresas'):
    """Full HTML page for an analyzed document (the dict built by the parser)."""
    body = '\n'.join(_company(c) for c in document.get('empresas', []))
    footer = []
    if document.get('version'):
        footer.append(f'Versión {_text(document["version"])}')
    if document.get('firma_digital'):
        footer.append(f'Firma digital: {_text(document["firma_digital"])}')
    footer_html = f'<footer>{" · ".join(footer)}</footer>' if footer else ''
    return (
        '<!DOCTYPE html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n'
        f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{_text(title)}</title>\n<style>{STYLE}</style>\n</head>\n<body>\n<main>\n'
        f'{body}\n{footer_html}\n</main>\n</body>\n</html>\n'
    )
