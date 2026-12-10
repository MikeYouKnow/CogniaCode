from pathlib import Path
import sys,subprocess,tempfile,os,json
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from Compilador.analyzer import analyze
from Compilador.runtime import execute
from Compilador.assembly import generate,build,AssemblyError

def main():
    count=0
    with tempfile.TemporaryDirectory(prefix='cognia_limits_') as folder:
        for source in ['mostrar(9223372036854775807 + 1);','entero a = -9223372036854775807 - 1;\nmostrar(-a);','mostrar(9223372036854775807 * 2);','mostrar(entero(9223372036854775808.0));']:
            r=analyze(source);assert r['ok']
            for optimized in (False,True):
                result=build(r,Path(folder)/'limit.exe',optimized=optimized)
                p=subprocess.run([result['executable']],capture_output=True,encoding='utf-8',timeout=10)
                assert p.returncode==1 and 'R_DESBORDAMIENTO' in p.stderr,(source,p.stdout,p.stderr)
            count+=1
        for source in ['mostrar(9223372036854775808);','mostrar("a\x00b");']:
            r=analyze(source);assert r['ok']
            for rows in [r['intermediate'],r['optimization']['instructions']]:
                try:generate(rows)
                except AssemblyError:pass
                else:raise AssertionError('Se acepto un literal no soportado')
            count+=1
        invalid=analyze('mostrar(x);')
        try:build(invalid,Path(folder)/'invalid.exe')
        except AssemblyError:pass
        else:raise AssertionError('Se genero codigo con errores semanticos')
        assert not (Path(folder)/'invalid.exe').exists();count+=1
        valid=analyze('mostrar(1);')
        try:build(valid,Path(folder)/'missing.exe',gcc=str(Path(folder)/'missing-gcc.exe'))
        except AssemblyError:pass
        else:raise AssertionError('No rechazo la falta de GCC')
        count+=1
        source='\n'.join('mostrar('+x+');' for x in ['1.2345678901234567','0.0001','0.000000000001','999999999999999.0','0.9999999999999999','2.2250738585072014','-0.00001','-0.1','1000000000000000.0'])
        r=analyze(source);expected=''.join(v+'\n' for v in execute(r)['output'])
        p=subprocess.run([build(r,Path(folder)/'floats.exe')['executable']],capture_output=True,encoding='utf-8',timeout=10)
        assert p.stdout==expected,(p.stdout,expected);count+=1
        env=dict(os.environ,PYTHONIOENCODING='utf-8')
        for flag in ['--json','--ir','--optimized-ir','--asm','--run']:
            p=subprocess.run([sys.executable,str(ROOT/'main.py'),str(ROOT/'Ejemplos'/'00_demostracion_final.cog'),flag],capture_output=True,encoding='utf-8',env=env,timeout=10)
            assert p.returncode==0 and p.stdout,(flag,p.stderr);count+=1
        p=subprocess.run([sys.executable,str(ROOT/'main.py'),str(ROOT/'Ejemplos'/'20_error_asignacion.cog'),'--asm'],capture_output=True,encoding='utf-8',env=env,timeout=10)
        assert p.returncode==2 and 'bloqueado' in p.stderr;count+=1
    print(f'{count} comprobaciones adicionales: limites, bloqueo, decimales y CLI: OK')
    (ROOT/'Pruebas'/'limites_verificados.json').write_text(json.dumps(dict(passed=count,date='2026-12-06'),indent=2),encoding='utf-8')
if __name__=='__main__':main()
