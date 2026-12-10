"""Backend directo IR -> GNU assembler x86 de 32 bits para Windows (MinGW)."""
import json
import math
import os
import shutil
import subprocess
from pathlib import Path
from Compilador.optimizer import constant

class AssemblyError(ValueError): pass

def find_gcc(explicit=None):
    candidates = [explicit] if explicit else [os.environ.get('COGNIACODE_GCC'),shutil.which('gcc'),r'C:\MinGW\bin\gcc.exe']
    for candidate in candidates:
        if candidate and Path(candidate).is_file(): return str(Path(candidate).resolve())
    raise AssemblyError('No se encontró GCC de MinGW de 32 bits. Configura COGNIACODE_GCC o usa --gcc.')

def generate(rows):
    """Codigo real, sin convertir el programa a C. C aporta solo el runtime."""
    if not rows: raise AssemblyError('No hay instrucciones para generar ensamblador.')
    strings, constants, slots = {}, {}, {}
    def string(text):
        if text not in strings: strings[text] = f'LC{len(strings)}'
        return strings[text]
    def operand(text):
        if text in slots: return f'DWORD PTR [{slots[text]}]'
        if text not in constants:
            try: value = constant(text)
            except (ValueError, OverflowError) as e: raise AssemblyError(f'Operando sin definición: {text}') from e
            if isinstance(value,str) and len(value)>100000:
                raise AssemblyError('El destino nativo admite texto de hasta 100000 caracteres.')
            if isinstance(value,str) and '\x00' in value:
                raise AssemblyError('El destino nativo no admite caracteres NUL en texto.')
            if isinstance(value,int) and not isinstance(value,bool) and not -(2**63)<=value<2**63:
                raise AssemblyError('El destino nativo admite enteros con signo de 64 bits; este literal excede el rango.')
            if isinstance(value,float) and not math.isfinite(value):
                raise AssemblyError('El destino nativo requiere decimales finitos.')
            constants[text] = (f'c_const_{len(constants)}',value)
        return f'DWORD PTR [{constants[text][0]}]'
    for row in rows:
        if row['result']: slots.setdefault(row['result'],f'v{len(slots)}')
    code=[]
    def call(name,args):
        size=((4*len(args)+15)//16)*16
        if size: code.append(f'    sub esp, {size}')
        for i,arg in enumerate(args):
            code.extend([f'    mov eax, {arg}',f'    mov DWORD PTR [esp+{i*4}], eax'])
        code.append(f'    call _{name}')
        if size: code.append(f'    add esp, {size}')
    for row in rows:
        op,a,b,dest = (row[k] for k in ('op','arg1','arg2','result'))
        code.append(f"    # IR {row['index']} / linea {row['line']} / {op}")
        call('cog_location',[str(row['line']),str(row['column'])])
        if op=='DECL': call('cog_uninit',[])
        elif op=='ASSIGN': code.append(f'    mov eax, {operand(a)}')
        elif op=='RESULT': call('cog_read',[operand(a)])
        elif op=='PRINT': call('cog_print',[operand(a)])
        elif op.startswith('CAST_'): call('cog_cast',[f'OFFSET FLAT:{string(op[5:])}',operand(a)])
        elif op in ('NEG','POS','NO'): call('cog_unary',[f'OFFSET FLAT:{string(op)}',operand(a)])
        elif op in ('+','-','*','/','CONCAT','<','>','<=','>=','==','!=','Y','O'):
            call('cog_binary',[f'OFFSET FLAT:{string(op)}',operand(a),operand(b)])
        else: raise AssemblyError(f'Operación no soportada por el backend: {op}')
        if dest: code.append(f'    mov DWORD PTR [{slots[dest]}], eax')
    body=code; code=[]
    call('__main',[]) # MinGW initialization (__main symbol is ___main).
    call('cog_init',[])
    for text,(label,value) in constants.items():
        if isinstance(value,bool): call('cog_bool',[str(int(value))])
        else:
            ctor='cog_text' if isinstance(value,str) else 'cog_float_literal' if isinstance(value,float) else 'cog_int_literal'
            call(ctor,[f'OFFSET FLAT:{string(value if isinstance(value,str) else text)}'])
        code.append(f'    mov DWORD PTR [{label}], eax')
    initial=code
    data=['.section .rdata,"dr"']
    for text,label in strings.items():
        # Bytes preserve UTF-8 and do not allow source code to become assembler.
        data += [label+':','    .byte '+','.join(str(n) for n in text.encode('utf-8')+b'\0')]
    data += ['.bss','.align 4']
    for label in list(slots.values())+[x[0] for x in constants.values()]: data += [label+':','    .space 4']
    return '\n'.join(['# CogniaCode / Windows x86 / GNU assembler, sintaxis Intel',
        '# Runtime: Compilador/native_runtime.c / ABI cdecl', '.intel_syntax noprefix',*data,
        '.text','.globl _main','_main:','    push ebp','    mov ebp, esp','    and esp, -16',
        *initial,*body,'    xor eax, eax','    mov esp, ebp','    pop ebp','    ret',''])

def build(report, destination, gcc=None, optimized=True):
    if not report['ok']: raise AssemblyError('Compilación con errores: no se puede generar un ejecutable.')
    executable=Path(destination).resolve()
    if executable.suffix.lower()!='.exe': executable=executable.with_suffix('.exe')
    compiler=find_gcc(gcc)
    env=dict(os.environ); env['PATH']=str(Path(compiler).parent)+os.pathsep+env.get('PATH','')
    target=subprocess.run([compiler,'-dumpmachine'],capture_output=True,text=True,env=env,timeout=15)
    if target.returncode or 'mingw' not in target.stdout or 'x86_64' in target.stdout:
        raise AssemblyError('Se requiere GCC MinGW de 32 bits (por ejemplo, mingw32 o i686-w64-mingw32).')
    rows=report['optimization']['instructions'] if optimized else report['intermediate']
    asm=generate(rows)
    executable.parent.mkdir(parents=True,exist_ok=True)
    source=executable.with_suffix('.s'); source.write_text(asm,encoding='utf-8')
    runtime=Path(__file__).with_name('native_runtime.c')
    process=subprocess.run([compiler,'-m32','-std=c99','-O2',str(source),str(runtime),'-o',str(executable),'-lm'],
                           capture_output=True,text=True,env=env,timeout=60)
    if process.returncode: raise AssemblyError('No se pudo ensamblar/enlazar:\n'+process.stderr)
    return dict(executable=str(executable),assembly=str(source),target=target.stdout.strip())
