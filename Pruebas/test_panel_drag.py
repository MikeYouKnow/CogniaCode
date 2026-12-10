"""Comprueba el arrastre real del divisor y la reutilización del canal de líneas."""
import ctypes
import sys
import time
from pathlib import Path
import tkinter as tk

ctypes.windll.user32.SetProcessDPIAware()
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from Interfaz.gui import App
from capture_window import capture

root = tk.Tk()
app = App(root)
root.geometry('1320x820+35+35')
errors = []
root.report_callback_exception = lambda *args: errors.append(str(args))

def pump(seconds=.05):
    until = time.perf_counter() + seconds
    while time.perf_counter() < until:
        root.update()
        time.sleep(.002)

app.editor.insert('1.0', '\n'.join(f'entero valor{i} = {i};' for i in range(100)))
pump()
split = app.split
split.sash_place(0, 0, 260)
pump()
before = app.editor.get('1.0', 'end-1c')
fonts = len(root.tk.call('font', 'names'))
original_items = tuple(app.gutter_items)

def begin():
    y = split.sash_coord(0)[1]
    assert split.identify(100, y + 2)
    split.event_generate('<ButtonPress-1>', x=100, y=y + 2)
    assert split.dragging

begin()
# Muchos eventos seguidos se agrupan; no acumulan un callback por evento.
for y in range(150, 350):
    split.event_generate('<B1-Motion>', x=100, y=y + 2)
assert split.resize_job is not None
pump()
assert split.sash_coord(0)[1] == 349, split.sash_coord(0)
for y in (140, 300, 180, 320, 260):
    split.event_generate('<B1-Motion>', x=100, y=y + 2)
    pump(.08)
    assert split.sash_coord(0)[1] == y, (y,split.sash_coord(0),errors)
    assert all(button.winfo_ismapped() for button in app.tab_buttons.values())
capture(root, ROOT/'Pruebas'/'capturas'/'08_arrastre_paneles.bmp')
split.event_generate('<ButtonRelease-1>', x=100, y=282)
pump()
assert split.sash_coord(0)[1] == 280
assert not split.dragging and split.resize_job is None and split.grab_current() is None

# El cursor cruza el editor o una pestaña antes del siguiente fotograma.
# Tk envía esos eventos al hijo aunque el contenedor tenga grab_set().
begin()
def child_event(widget, event, y):
    root_y = split.winfo_rooty() + y + 2
    widget.event_generate(event, x=10, y=root_y-widget.winfo_rooty(),
                          rootx=widget.winfo_rootx()+10, rooty=root_y)
for target, y in ((app.editor, 160), (app.tab_buttons['Consola'], 340),
                  (app.editor, 210)):
    child_event(target, '<B1-Motion>', y)
    pump(.08)
    assert split.sash_coord(0)[1] == y, ('Arrastre sobre un hijo detenido', y, split.sash_coord(0))
child_event(app.tab_buttons['Consola'], '<ButtonRelease-1>', 230)
pump()
assert split.sash_coord(0)[1] == 230
assert not split.dragging and split.grab_current() is None
assert not split.drag_widgets and split.drag_tag not in app.editor.bindtags()
# Repetir el gesto no acumula enlaces ni deja la captura activa.
editor_tags=app.editor.bindtags()
for _ in range(3):
    begin()
    child_event(app.editor, '<B1-Motion>', 310)
    pump(.08)
    child_event(app.editor, '<ButtonRelease-1>', 310)
    assert not split.dragging and app.editor.bindtags()==editor_tags

begin()
split.event_generate('<B1-Motion>', x=100, y=-500)
pump()
assert split.sash_coord(0)[1] >= 120
split.event_generate('<ButtonRelease-1>', x=100, y=5000)
pump()
assert split.winfo_height()-split.sash_coord(0)[1]-8 >= 230

split.sash_place(0, 0, 260)
pump()
begin()
split.event_generate('<B1-Motion>', x=100, y=180)
pump()
app.editor.focus_force()
pump()
app.editor.event_generate('<Escape>')
pump()
assert split.sash_coord(0)[1] == 260
assert app.editor.get('1.0', 'end-1c') == before
assert tuple(app.gutter_items[:len(original_items)]) == original_items
assert len(root.tk.call('font', 'names')) == fonts
assert not errors, errors
app.motion.close()
root.destroy()
print('Arrastre agrupado, posición final, límites, cancelación y contenido conservado: OK')
