from pathlib import Path
import sys, time, json, tempfile,ctypes,subprocess,os
ctypes.windll.user32.SetProcessDPIAware()
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import tkinter as tk
from Interfaz.gui import App, filedialog
from Compilador.analyzer import analyze
from Compilador.runtime import execute
OUT=ROOT/'Pruebas'/'capturas';OUT.mkdir(exist_ok=True)
root=tk.Tk();app=App(root);root.geometry('1400x880+30+30')
root.update()
source=(ROOT/'Ejemplos'/'00_demostracion_final.cog').read_text(encoding='utf-8-sig')
app.set_source(source,'00_demostracion_final.cog');root.update();r=app.run();root.update()
assert r['ok'] and r['execution']['output']==['Hola CogniaCode','Resultado: 14','Mitad: 2.5','verdadero']
app.font_size=12;app.resize_font(0);app.split.sash_place(0,0,235);root.update()
def snap(tab,name):
    app.show_tab(tab);root.update();time.sleep(.15);root.update()
    from capture_window import capture
    capture(root,OUT/name)

snap('Optimización','01_optimizacion.png')
snap('Ensamblador','02_ensamblador.png')
with tempfile.TemporaryDirectory(prefix='cognia_gui_') as folder:
    file=Path(folder)/'prueba.cogir'
    filedialog.asksaveasfilename=lambda **kwargs:str(file)
    app.show_tab('Optimización');app.export_ir()
    data=json.loads(file.read_text(encoding='utf-8'));assert data['optimized'] and data['quadruples']==r['optimization']['instructions']
    file=Path(folder)/'prueba.s';app.export_asm();assert '_main:' in file.read_text(encoding='utf-8')
    file=ROOT/'Ejemplos'/'00_demostracion_final.exe'
    app.build_native()
    deadline=time.monotonic()+30
    while app.native_busy and time.monotonic()<deadline:root.update();time.sleep(.03)
    assert not app.native_busy,'La generacion nativa no termino'
    output=app.stage_outputs['Salida nativa'].get('1.0','end-1c')
    assert 'EJECUCIÓN NATIVA COMPLETADA' in output,output
    assert 'Hola CogniaCode' in output,output
    snap('Salida nativa','03_salida_nativa.png')
app.set_source('entero a = 2.5;','error.cog');root.update();app.run();root.update()
assert 'bloquead' in app.stage_outputs['Ensamblador'].get('1.0','end').lower()
snap('Análisis semántico','04_error.png')
# Verify editing invalidates compiled output before another export.
app.editor.insert('end','\nmostrar(a);');root.update()
assert app.report is None
app.motion.close();root.destroy()
print('UI: ejecucion optimizada, exportacion IR, exportacion ASM, generacion/ejecucion EXE, bloqueo por error y limpieza al editar: OK')
