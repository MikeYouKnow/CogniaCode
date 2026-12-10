"""CogniaCode: analisis, optimizacion, IR, ensamblador y ejecutable Windows."""
import argparse
import json
import subprocess
from pathlib import Path
from Compilador.analyzer import analyze, format_report
from Compilador.intermediate import format_intermediate
from Compilador.optimizer import format_optimization
from Compilador.runtime import execute
from Compilador.assembly import generate, build, AssemblyError
from Interfaz.stage_views import format_console

def main():
    parser=argparse.ArgumentParser(description='CogniaCode: compilador educativo y backend Windows x86')
    parser.add_argument('file',nargs='?')
    parser.add_argument('--gui',action='store_true')
    parser.add_argument('--run',action='store_true',help='Ejecutar IR en el interprete')
    parser.add_argument('--no-opt',action='store_true',help='Usar IR original para ejecutar o generar ensamblador')
    parser.add_argument('--build-exe',metavar='ARCHIVO.exe',help='Ensamblar y enlazar para Windows x86')
    parser.add_argument('--gcc',help='Ruta a GCC MinGW de 32 bits')
    output=parser.add_mutually_exclusive_group()
    output.add_argument('--json',action='store_true')
    output.add_argument('--ir',action='store_true')
    output.add_argument('--optimized-ir',action='store_true')
    output.add_argument('--asm',action='store_true',help='Mostrar ensamblador GNU x86 de 32 bits')
    args=parser.parse_args()
    if args.gui:
        from Interfaz.gui import launch
        launch();return 0
    import sys
    try: source=Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    except (OSError,UnicodeError) as error:
        print(f'No se pudo leer el archivo: {error}',file=sys.stderr);return 2
    report=analyze(source)
    rows=report['intermediate'] if args.no_opt else report['optimization']['instructions']
    if args.run: report['execution']=execute(dict(report,intermediate=rows))
    try:
        if args.build_exe: report['native_build']=build(report,args.build_exe,gcc=args.gcc,optimized=not args.no_opt)
        if args.asm:
            if not report['ok']: raise AssemblyError('Ensamblador bloqueado por errores de compilación.')
            print(generate(rows))
        elif args.json: print(json.dumps(report,ensure_ascii=False,indent=2))
        elif args.optimized_ir: print(format_optimization(report))
        elif args.ir: print(format_intermediate(report))
        elif args.run: print(format_console(report))
        else: print(format_report(report))
        if args.build_exe and not args.json: print('Ejecutable generado: '+report['native_build']['executable'])
    except (AssemblyError,OSError,subprocess.TimeoutExpired) as error:
        print(str(error),file=sys.stderr);return 2
    return 0 if report['ok'] and (not args.run or report['execution']['ok']) else 1

if __name__=='__main__': raise SystemExit(main())
