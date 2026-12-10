from pathlib import Path
import sys,subprocess,json,tempfile,hashlib
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from Compilador.analyzer import analyze
from Compilador.runtime import execute
from Compilador.assembly import build,generate,AssemblyError
CASES=[
('01_precedencia','entero total = 2 + 3 * 4;\nmostrar(total);',['14']),
('02_parentesis','mostrar((2 + 3) * 4);',['20']),
('03_decimales','decimal a = 10.50;\nmostrar(a * 5);\nmostrar(5 / 2);',['52.5','2.5']),
('04_textos','texto nombre = "Miguel";\nmostrar("Hola, " + nombre);',['Hola, Miguel']),
('05_conversion','decimal a = 52.5;\nentero b = entero(a);\nmostrar("Total: " + texto(b));',['Total: 52']),
('06_logicos','logico a = 5 > 2 Y NO falso;\nmostrar(a);\nmostrar(falso O verdadero);',['verdadero','verdadero']),
('07_caracter','caracter c = caracter("Á");\nmostrar(c);\nmostrar(texto(c) + "!");',['Á','Á!']),
('08_reasignacion','entero a = 2;\nentero b = a + 1;\na = 9;\nmostrar(b);\nmostrar(a);',['3','9']),
('09_silencio','entero a = 3;\na = a + 2;\n5 + 7;',[]),
('10_signos','mostrar(-8 + +3);\nmostrar(-5 / 2);',['-5','-2.5']),
('11_precision','mostrar(0.1 + 0.2);\nmostrar(1.0);\nmostrar(-0.0);',['0.30000000000000004','1.0','-0.0']),
('12_exponentes','mostrar(0.00001);\nmostrar(10000000000000000.0);',['1e-05','1e+16']),
('13_unicode','texto ñ = "Español 😀";\nmostrar(ñ);',['Español 😀']),
('14_escapes','mostrar("línea\\nsegunda");',['línea\nsegunda']),
('15_comparaciones','mostrar(2 == 2.0);\nmostrar("A" != "B");\nmostrar(4 <= 4);\nmostrar(4 >= 5);',['verdadero','verdadero','verdadero','falso']),
('16_inicializar','entero x;\nx = 7;\nmostrar(x);',['7']),
('17_entero64','entero x = 9007199254740993;\nmostrar(x + 1);\nmostrar(x > 9007199254740992);',['9007199254740994','verdadero']),
('18_error_lexico','entero a = 2 @ 3;','L01'),
('19_error_sintactico','mostrar(2 + );','S01'),
('20_error_asignacion','entero a = 2.5;','E_ASIGNACION'),
('21_error_declaracion','mostrar(noExiste);','E_NO_DECLARADO'),
('22_error_inicializacion','entero a;\nmostrar(a);','E_NO_INICIALIZADO'),
('23_error_duplicado','entero a = 1;\nentero a = 2;','E_DUPLICADO'),
('24_error_operador','mostrar("Edad: " + 20);','E_OPERADOR'),
('25_error_conversion','mostrar(entero("20"));','E_CONVERSION'),
('26_error_caracter',"caracter a = 'AB';",'E_CARACTER'),
('27_error_reservado','entero mostrar = 1;','E_RESERVADO'),
('28_division_cero','mostrar("antes");\nmostrar(4 / 0);\nmostrar("después");','R_DIVISION_CERO'),
('29_sin_cortocircuito','mostrar(falso Y (1 / 0 > 0));','R_DIVISION_CERO'),
('30_error_destino','a = 2;','E_DESTINO'),
]

def main():
    records=[]
    examples=ROOT/'Ejemplos';examples.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='cognia_native_') as folder:
        for name,source,expected in CASES:
            (examples/(name+'.cog')).write_text(source+'\n',encoding='utf-8')
            report=analyze(source)
            a=execute(report);b=execute(dict(report,intermediate=report['optimization']['instructions']))
            for key in ('ok','ran','values','trace','output','error'):
                assert a[key]==b[key],(name,'original vs optimizado',key,a,b)
            if isinstance(expected,list): assert a['ok'] and a['output']==expected,(name,a,expected)
            elif expected.startswith('R_'): assert report['ok'] and a['error']['code']==expected,(name,a)
            else:
                errors=[r['code'] for r in report['results'] if not r['ok']]
                assert expected in errors and not report['intermediate'] and not a['ran'],(name,errors)
            native=[]
            if report['ok']:
                for optimized in (False,True):
                    result=build(report,Path(folder)/(name+str(optimized)+'.exe'),optimized=optimized)
                    p=subprocess.run([result['executable']],capture_output=True,encoding='utf-8',timeout=10)
                    expected_stdout=''.join(v+'\n' for v in a['output'])
                    assert p.stdout==expected_stdout,(name,'native stdout',optimized,p.stdout,expected_stdout)
                    if a['ok']: assert p.returncode==0 and not p.stderr,(name,p.stderr)
                    else: assert p.returncode==1 and a['error']['code'] in p.stderr,(name,p.stderr)
                    native.append(dict(optimized=optimized,exit=p.returncode,stdout=p.stdout,stderr=p.stderr))
            records.append(dict(name=name,expected=expected,original_count=len(report['intermediate']),
                                optimized_count=report['optimization']['after'],native=native,passed=True))
            print(name,'OK',flush=True)
    (ROOT/'Pruebas'/'resultados_verificados.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'{len(records)} casos verificados.')
if __name__=='__main__':main()
