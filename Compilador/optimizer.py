"""Optimizacion local conservadora de cuadruplos (sin eval ni exec)."""
import json
import math
import operator
from Compilador.models import Token
from Compilador.semantic import literal_content
from Compilador.runtime import display

BINARY = {'+': operator.add, '-': operator.sub, '*': operator.mul,
          '/': operator.truediv, 'CONCAT': operator.add, '<': operator.lt,
          '>': operator.gt, '<=': operator.le, '>=': operator.ge,
          '==': operator.eq, '!=': operator.ne, 'Y': lambda a,b:a and b,
          'O': lambda a,b:a or b}

def constant(text):
    if not text or text.startswith('%'):
        raise ValueError('No es constante')
    if text in ('verdadero', 'falso'):
        return text == 'verdadero'
    if text.startswith(('"', "'")):
        return literal_content(Token('', text, 1))
    return float(text) if '.' in text else int(text)

def spelling(value):
    if isinstance(value, bool): return 'verdadero' if value else 'falso'
    if isinstance(value, str):
        if any(ord(c)<32 and c not in '\n\r\t' for c in value):
            raise ValueError('Escape no soportado')
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, float):
        if not math.isfinite(value): raise ValueError('Fuera de rango')
        # El lector del IR no acepta notacion cientifica. Conservar la operacion.
        text = repr(value)
        if 'e' in text.lower(): raise ValueError('Literal exponencial no soportado')
        return text
    if isinstance(value, int) and not -(2**63) <= value < 2**63:
        raise ValueError('Fuera de rango')
    return str(value)

def optimize(rows):
    """Plegar solo operaciones constantes seguras y propagar sus temporales.

    No elimina DECL, ASSIGN, PRINT ni RESULT. No propaga variables mutables.
    Una operacion que puede fallar se conserva con su ubicacion original.
    """
    constants, optimized, changes = {}, [], []
    for original in rows:
        row = dict(original)
        for key in ('arg1', 'arg2'):
            old = row[key]
            if old in constants:
                row[key] = constants[old]
                changes.append(dict(technique='Propagación de constantes', line=row['line'],
                                    before=old, after=row[key], index=original['index']))
        op = row['op']
        foldable = op in BINARY or op in ('NEG','POS','NO') or op.startswith('CAST_')
        if foldable and row['result'].startswith('%'):
            try:
                a = constant(row['arg1'])
                operands = [a] + ([constant(row['arg2'])] if op in BINARY else [])
                if any(isinstance(x,int) and not isinstance(x,bool) and not -(2**63)<=x<2**63 for x in operands):
                    raise ValueError('Fuera de rango nativo')
                if op in BINARY: value = BINARY[op](a, constant(row['arg2']))
                elif op in ('NEG','POS','NO'):
                    value = {'NEG':operator.neg,'POS':operator.pos,'NO':operator.not_}[op](a)
                else:
                    value = {'entero':int,'decimal':float,'texto':display,
                             'caracter':str,'logico':bool}[op[5:]](a)
                if isinstance(value, str) and len(value)>100000:
                    raise ValueError('Texto demasiado largo')
                literal = spelling(value)
            except (ValueError, TypeError, OverflowError, ZeroDivisionError, KeyError):
                pass
            else:
                constants[row['result']] = literal
                changes.append(dict(technique='Plegado de constantes',line=row['line'],
                                    before=f"{row['result']} = {row['arg1']} {op} {row['arg2']}".strip(),
                                    after=literal,index=original['index']))
                continue
        row['index'] = len(optimized)+1
        optimized.append(row)
    return dict(instructions=optimized, changes=changes, before=len(rows), after=len(optimized),
                removed=len(rows)-len(optimized))

def format_optimization(report):
    from Compilador.intermediate import format_intermediate
    if not report['ok']: return 'Optimización bloqueada: corrige los errores de compilación.'
    opt = report['optimization']
    lines = ['OPTIMIZACIÓN LOCAL', '', f"Cuádruplos originales: {opt['before']}",
             f"Cuádruplos optimizados: {opt['after']}",f"Cuádruplos eliminados: {opt['removed']}",
             '', 'CAMBIOS', '']
    lines += [f"Línea {c['line']} | {c['technique']}: {c['before']} -> {c['after']}" for c in opt['changes']]
    if not opt['changes']: lines.append('No se encontraron operaciones constantes seguras para simplificar.')
    lines += ['',format_intermediate(dict(report, intermediate=opt['instructions']))]
    return '\n'.join(lines)
