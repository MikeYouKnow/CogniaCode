import sys,time,tempfile,ctypes
ctypes.windll.user32.SetProcessDPIAware()
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
import tkinter as tk
from Interfaz.gui import App,filedialog,messagebox
from capture_window import capture
root=tk.Tk();app=App(root);root.geometry('1320x820+35+35');root.update()
errors=[];root.report_callback_exception=lambda *e:errors.append(str(e))
def pump(seconds=.2):
    end=time.monotonic()+seconds
    while time.monotonic()<end:root.update();time.sleep(.005)
def click(button):
    button.event_generate('<Button-1>',x=15,y=15);button.event_generate('<ButtonRelease-1>',x=15,y=15);root.update()
assert len(app.documents)==1
first=app.current_document['id']
app.editor.insert('1.0','entero total = 2 + 3 * 4;\nmostrar(total);');root.update()
click(app.new_button);assert len(app.documents)==2
second=app.current_document['id'];assert first!=second and not app.editor.get('1.0','end-1c')
app.editor.insert('1.0','mostrar("segundo");');root.update()
click(app.file_buttons[first]);assert 'total' in app.editor.get('1.0','end-1c') and app.saved_source==''
assert app.run()['execution']['output']==['14']
click(app.file_buttons[second]);assert app.editor.get('1.0','end-1c')=='mostrar("segundo");'
with tempfile.TemporaryDirectory() as folder:
    target=Path(folder)/'segundo.cog';filedialog.asksaveasfilename=lambda **kw:str(target)
    assert app.save_file() and target.read_text(encoding='utf-8')=='mostrar("segundo");'
    app.switch_document(first);filedialog.askopenfilename=lambda **kw:str(target)
    app.open_file();assert len(app.documents)==2 and app.current_document['id']==second
    app.editor.insert('end','\nmostrar(2);');root.update()
    messagebox.askyesnocancel=lambda *a,**kw:None
    app.close_document();assert len(app.documents)==2
    messagebox.askyesnocancel=lambda *a,**kw:False
    app.close_document();assert len(app.documents)==1 and app.current_document['id']==first
    assert 'total' in app.editor.get('1.0','end-1c')
# One zoom group, shared by editor and all outputs.
assert not hasattr(app,'motion_button') and len(app.font_controls.winfo_children())==3
app.resize_font(1);assert app.font_value.cget('text')==str(app.font_size)
for out in app.stage_outputs.values():assert str(app.font_size) in out.cget('font')
click(app.collapse_button);assert not app.sidebar_visible and app.sidebar_rail.winfo_ismapped()
click(app.expand_button);assert app.sidebar_visible and app.sidebar_full.winfo_ismapped()
# A single transition timer; no growing font pool under repeated hovering.
pump();font_count=len(root.tk.call('font','names'))
for _ in range(100):
    app.new_button.transition(True);app.new_button.transition(False)
    app.tab_buttons['Optimización'].set_active(True);app.tab_buttons['Optimización'].set_active(False)
assert len(app.motion.jobs)<=1
pump(.3);assert not app.motion.jobs and app.motion.timer is None
assert len(root.tk.call('font','names'))==font_count
# Tooltip and keyboard action remain available on icon-only controls.
app.new_button.show_tip();assert app.new_button.tip.winfo_exists();app.new_button.hide_tip()
app.new_button.invoke();third=app.current_document['id'];assert third not in (first,second)
app.editor.insert('1.0','mostrar("Nuevo archivo listo");');root.update()
app.switch_document(first);app.run();app.show_tab('Optimización');root.update()
app.split.sash_place(0,0,230)
for name,width in [('05_interfaz',1320),('06_compacta',1050)]:
    root.geometry(f'{width}x820+35+35');pump(.15)
    capture(root,ROOT/'Pruebas'/'capturas'/(name+'.bmp'))
app.toggle_sidebar();root.update();capture(root,ROOT/'Pruebas'/'capturas'/'07_panel_oculto.bmp')
assert not errors,errors
app.motion.close();root.destroy()
print('Nuevos archivos, cambio, guardado, apertura sin duplicados, cancelacion, cierre, zoom unico, panel reversible, tooltips y animaciones: OK')
