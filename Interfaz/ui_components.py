"""Componentes visuales y transiciones no bloqueantes para Tkinter."""
import tkinter as tk
from tkinter import font as tkfont

COLORS = {'bg':'#151719','sidebar':'#191c1f','panel':'#1c2024','editor':'#181b1e',
          'raised':'#24292e','hover':'#2c3339','border':'#30373d','text':'#e4e8eb',
          'muted':'#9aa5ae','subtle':'#707d87','accent':'#a4e5c0','accent_dark':'#203c31',
          'red':'#f1a0a5','red_bg':'#38272d','blue':'#9fbce8','yellow':'#e6c88d','violet':'#c1b1e4'}

def blend(a,b,t):
    return '#'+''.join(f'{round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t):02x}' for i in (1,3,5))

class Motion:
    """Un reloj para todas las transiciones; solo anima color, nunca geometría."""
    def __init__(self,root):
        self.root=root; self.enabled=True; self.jobs={}; self.timer=None
    def cancel(self,key): self.jobs.pop(key,None)
    def tween(self,key,callback,duration=100):
        from time import perf_counter
        self.cancel(key)
        if not self.enabled:
            callback(1); return
        self.jobs[key]=(perf_counter(),max(duration,1)/1000,callback)
        if self.timer is None: self.timer=self.root.after(16,self.tick)
    def tick(self):
        from time import perf_counter
        self.timer=None; now=perf_counter()
        for key,job in list(self.jobs.items()):
            if self.jobs.get(key) is not job: continue
            start,duration,callback=job
            t=min(1,(now-start)/duration)
            try: callback(t*t*(3-2*t))
            except tk.TclError: self.cancel(key); continue
            if t>=1 and self.jobs.get(key) is job: self.cancel(key)
        if self.jobs: self.timer=self.root.after(16,self.tick)
    def close(self):
        self.jobs.clear()
        if self.timer is not None:
            try: self.root.after_cancel(self.timer)
            except tk.TclError: pass
            self.timer=None

class Button(tk.Canvas):
    """Control con iconos vectoriales, ayuda y objetos Canvas reutilizados."""
    def __init__(self,parent,text,command,motion,width=110,height=38,primary=False,surface=None,anchor='center',icon=None,tooltip=None):
        self.surface=surface or COLORS['panel']
        self.normal_font=tkfont.Font(font=('Segoe UI',10))
        self.bold_font=tkfont.Font(font=('Segoe UI',10,'bold'))
        if width!=1 and anchor=='center':
            width=max(width,(self.bold_font.measure(text)+28+(26 if icon else 0)) if text else 40)
        height=max(height,self.bold_font.metrics('linespace')+12)
        super().__init__(parent,width=width,height=height,bg=self.surface,highlightthickness=0,bd=0,takefocus=True,cursor='hand2')
        self.text,self.command,self.motion=text,command,motion
        self.primary,self.anchor,self.active,self.focused=primary,anchor,False,False
        self.icon=icon; self.tooltip=tooltip or text; self.tip_job=None; self.tip=None
        self.fill=COLORS['accent'] if primary else self.surface
        self.pressed=False; self.icon_items=[]; self.icon_signature=None
        self.bind('<Configure>',lambda e:self.draw())
        self.bind('<Enter>',self.enter); self.bind('<Leave>',self.leave)
        self.bind('<Button-1>',self.press); self.bind('<ButtonRelease-1>',self.release)
        self.bind('<Return>',lambda e:self.invoke()); self.bind('<space>',lambda e:self.invoke())
        self.bind('<FocusIn>',lambda e:self.focus_change(True)); self.bind('<FocusOut>',lambda e:self.focus_change(False))
        self.bind('<Destroy>',self.destroyed)
    def invoke(self): self.hide_tip(); self.command(); return 'break'
    def press(self,event): self.pressed=True; self.focus_set(); self.hide_tip()
    def release(self,event):
        pressed=self.pressed; self.pressed=False
        if pressed and 0<=event.x<self.winfo_width() and 0<=event.y<self.winfo_height(): return self.invoke()
    def enter(self,event=None):
        self.transition(True); self.hide_tip()
        if self.tooltip: self.tip_job=self.after(500,self.show_tip)
    def leave(self,event=None): self.transition(False); self.hide_tip()
    def show_tip(self):
        self.tip_job=None
        if not self.winfo_exists(): return
        self.tip=tk.Toplevel(self); self.tip.wm_overrideredirect(True)
        self.tip.attributes('-topmost',True)
        hint=tk.Label(self.tip,text=self.tooltip,bg=COLORS['raised'],fg=COLORS['text'],font=('Segoe UI',9),padx=10,pady=7,justify='left')
        hint.pack(); self.tip.update_idletasks()
        x=min(self.winfo_rootx(),self.winfo_screenwidth()-self.tip.winfo_reqwidth()-12)
        y=min(self.winfo_rooty()+self.winfo_height()+6,self.winfo_screenheight()-self.tip.winfo_reqheight()-12)
        self.tip.geometry(f'+{max(0,x)}+{max(0,y)}')
    def hide_tip(self):
        if self.tip_job is not None:
            try: self.after_cancel(self.tip_job)
            except tk.TclError: pass
            self.tip_job=None
        if self.tip is not None:
            try: self.tip.destroy()
            except tk.TclError: pass
            self.tip=None
    def destroyed(self,event):
        if event.widget is self: self.motion.cancel(str(self)); self.hide_tip()
    def focus_change(self,value): self.focused=value; self.draw()
    def set_active(self,value):
        if self.active==value: return
        self.active=value; self.motion.cancel(str(self))
        self.fill=COLORS['accent'] if self.primary else COLORS['accent_dark'] if value else self.surface
        self.draw()
    def set_text(self,text):
        if self.text!=text: self.text=text; self.draw()
    def transition(self,hover):
        start=self.fill
        target=('#b5ebcc' if hover else COLORS['accent']) if self.primary else (COLORS['hover'] if hover else COLORS['accent_dark'] if self.active else self.surface)
        if start==target: self.motion.cancel(str(self)); return
        self.motion.tween(str(self),lambda t:self.paint(blend(start,target,t)),100)
    def paint(self,color):
        if not self.winfo_exists(): return
        self.fill=color
        if hasattr(self,'shape_id'): self.itemconfigure(self.shape_id,fill=color,outline=COLORS['accent'] if self.focused else color)
    def draw_icon(self,x,y,color):
        signature=(self.icon,x,y,color)
        if signature==self.icon_signature: return
        self.icon_signature=signature
        for item in self.icon_items: self.delete(item)
        self.icon_items=[]
        def line(*xy,**kw):
            pts=[v+(x if i%2==0 else y) for i,v in enumerate(xy)]
            self.icon_items.append(self.create_line(*pts,fill=color,width=1.8,capstyle='round',joinstyle='round',**kw))
        def rect(a,b,c,d):
            self.icon_items.append(self.create_rectangle(x+a,y+b,x+c,y+d,outline=color,width=1.6))
        def poly(*xy):
            pts=[v+(x if i%2==0 else y) for i,v in enumerate(xy)]
            self.icon_items.append(self.create_polygon(*pts,fill=color,outline=color))
        k=self.icon
        if k=='plus': line(10,3,10,17); line(3,10,17,10)
        elif k=='folder': line(2,7,2,4,8,4,10,6,18,6,18,16,2,16,2,7,18,7)
        elif k=='save': rect(3,2,17,18); rect(6,2,14,7); rect(6,11,14,18)
        elif k=='play': poly(5,2,18,10,5,18)
        elif k=='download': line(10,2,10,13); line(5,9,10,14,15,9); line(3,14,3,18,17,18,17,14)
        elif k=='copy': rect(7,6,17,18); line(13,6,13,2,3,2,3,14,7,14)
        elif k in ('collapse','expand'):
            rect(2,3,18,17); line(7,3,7,17)
            if k=='collapse': line(14,7,11,10,14,13)
            else: line(11,7,14,10,11,13)
        elif k=='terminal': rect(2,3,18,17); line(5,7,8,10,5,13); line(11,13,15,13)
        elif k=='exe': rect(2,3,18,17); line(2,7,18,7); poly(8,9,14,12,8,15)
        elif k=='tree': rect(7,1,13,6); line(10,6,10,10); line(4,10,16,10); line(4,10,4,14); line(16,10,16,14); rect(1,14,7,19); rect(13,14,19,19)
        elif k=='check': line(3,10,8,15,17,5)
        elif k=='code': line(6,4,1,10,6,16); line(14,4,19,10,14,16); line(12,2,8,18)
        elif k=='spark': poly(11,1,3,11,9,11,8,19,17,8,11,8)
        elif k=='chip':
            rect(5,5,15,15)
            for v in (7,13): line(v,1,v,5); line(v,15,v,19); line(1,v,5,v); line(15,v,19,v)
        elif k=='tokens': rect(2,2,8,8); rect(12,2,18,8); rect(2,12,8,18); rect(12,12,18,18)
        elif k=='close': line(5,5,15,15); line(15,5,5,15)
        else: line(4,2,12,2,17,7,17,18,4,18,4,2); line(12,2,12,7,17,7)
    def draw(self):
        w,h=self.winfo_width(),self.winfo_height(); r=7
        points=(1+r,1,w-r-1,1,w-1,1,w-1,r+1,w-1,h-r-1,w-1,h-1,w-r-1,h-1,1+r,h-1,1,h-1,1,h-r-1,1,1+r,1,1)
        if not hasattr(self,'shape_id'):
            self.shape_id=self.create_polygon(*points,smooth=True)
            self.accent_id=self.create_line(0,0,0,0,width=2,fill=COLORS['accent'])
            self.text_id=self.create_text(0,0)
        color='#17281f' if self.primary else COLORS['accent'] if self.active else COLORS['text']
        self.coords(self.shape_id,*points)
        self.itemconfigure(self.shape_id,fill=self.fill,outline=COLORS['accent'] if self.focused else self.fill)
        self.coords(self.accent_id,12,h-3,max(12,w-12),h-3)
        self.itemconfigure(self.accent_id,state='normal' if self.active and not self.primary else 'hidden')
        font=self.bold_font if self.active or self.primary else self.normal_font
        shown=self.text; inset=28+(26 if self.icon else 0)
        if self.anchor=='w':
            while shown and font.measure(shown)>max(1,w-inset): shown=shown[:-1]
            if shown!=self.text: shown=shown[:-1]+'…' if shown else '…'
        elif self.icon and font.measure(shown)+inset>w: shown=''
        text_width=font.measure(shown)
        if self.icon:
            start=12 if self.anchor=='w' else (w-(text_width+28 if shown else 20))/2
            self.draw_icon(start,(h-20)/2,color)
            tx=start+28 if shown else w/2; anch='w'
        else: tx=13 if self.anchor=='w' else w/2; anch=self.anchor
        self.coords(self.text_id,tx,h/2)
        self.itemconfigure(self.text_id,text=shown,anchor=anch,fill=color,font=font)


def label(parent,text,size=10,color='text',bold=False,**kwargs):
    return tk.Label(parent,text=text,font=('Segoe UI',size,'bold' if bold else 'normal'),bg=parent.cget('bg'),fg=COLORS.get(color,color),**kwargs)

class SmoothPanedWindow(tk.PanedWindow):
    """Arrastre directo: agrupa eventos del ratón en un cambio por fotograma."""
    def __init__(self,parent,**kwargs):
        super().__init__(parent,**kwargs)
        self.dragging=False; self.drag_offset=0; self.pending_y=None; self.resize_job=None
        self.drag_tag=f'CogniaDividerDrag{id(self)}'; self.drag_widgets=[]
        self.bind_class(self.drag_tag,'<B1-Motion>',self.drag)
        self.bind_class(self.drag_tag,'<ButtonRelease-1>',self.end_drag)
        self.bind_class(self.drag_tag,'<Escape>',self.cancel_drag)
        self.bind('<ButtonPress-1>',self.start_drag)
        self.bind('<B1-Motion>',self.drag)
        self.bind('<ButtonRelease-1>',self.end_drag)
        self.bind('<Escape>',self.cancel_drag)
        self.bind('<Destroy>',self.cleanup)
    def start_drag(self,event):
        hit=self.identify(event.x,event.y)
        if not hit or str(hit[-1]) not in ('sash','handle'): return
        self.dragging=True; self.drag_offset=event.y-self.sash_coord(0)[1]
        self.pending_y=None; self.original_y=self.sash_coord(0)[1]
        # El grab de Tk también permite eventos a los descendientes. Intercepta
        # primero sus movimientos mientras se arrastra, antes de Text/Canvas.
        pending=[self.winfo_toplevel()]
        while pending:
            widget=pending.pop(); pending.extend(widget.winfo_children())
            widget.bindtags((self.drag_tag,)+widget.bindtags())
            self.drag_widgets.append(widget)
        self.grab_set()
        return 'break'
    def pointer_y(self,event):
        return event.y_root-self.winfo_rooty()-self.drag_offset
    def drag(self,event):
        if not self.dragging: return
        self.pending_y=self.pointer_y(event)
        if self.resize_job is None: self.resize_job=self.after(16,self.apply_position)
        return 'break'
    def apply_position(self):
        self.resize_job=None
        if self.pending_y is None: return
        panes=self.panes()
        if len(panes)<2: return
        low=int(self.panecget(panes[0],'minsize'))
        high=max(low,self.winfo_height()-int(self.panecget(panes[1],'minsize'))-int(self.cget('sashwidth')))
        y=max(low,min(high,int(self.pending_y))); self.pending_y=None
        if self.sash_coord(0)[1]!=y:
            self.sash_place(0,0,y)
            # Completa geometría y repintado antes del siguiente movimiento.
            # update_idletasks no procesa nuevos eventos de ratón recursivamente.
            self.update_idletasks()
    def stop_timer(self):
        if self.resize_job is not None:
            self.after_cancel(self.resize_job); self.resize_job=None
    def end_drag(self,event):
        if not self.dragging: return
        self.pending_y=self.pointer_y(event)
        self.stop_timer(); self.apply_position(); self.dragging=False
        self.release_tracking()
        return 'break'
    def release_tracking(self):
        for widget in self.drag_widgets:
            if widget.winfo_exists():
                widget.bindtags(tuple(tag for tag in widget.bindtags() if tag!=self.drag_tag))
        self.drag_widgets.clear()
        if self.grab_current() is self: self.grab_release()
    def cancel_drag(self,event=None):
        if not self.dragging: return
        self.stop_timer(); self.pending_y=self.original_y; self.apply_position(); self.dragging=False
        self.release_tracking()
        return 'break'
    def cleanup(self,event):
        if event.widget is self:
            self.stop_timer(); self.pending_y=None; self.dragging=False
            self.release_tracking()
            for sequence in ('<B1-Motion>','<ButtonRelease-1>','<Escape>'):
                self.unbind_class(self.drag_tag,sequence)

class Scrollbar(tk.Canvas):
    """Barra discreta sin flechas; admite arrastre, clic en pista y rueda."""
    def __init__(self,parent,orient='vertical',command=None):
        self.orient,self.command=orient,command
        self.low,self.high=0.0,1.0; self.drag_start=None; self.over=False; self.thumb=None; self.thumb_state=None
        super().__init__(parent,width=9 if orient=='vertical' else 0,height=9 if orient=='horizontal' else 0,bg=COLORS['editor'],highlightthickness=0,bd=0)
        self.bind('<Configure>',lambda e:self.draw())
        self.bind('<Button-1>',self.press); self.bind('<B1-Motion>',self.drag)
        self.bind('<ButtonRelease-1>',lambda e:setattr(self,'drag_start',None))
        self.bind('<Enter>',lambda e:self.hover(True)); self.bind('<Leave>',lambda e:self.hover(False))
    def configure(self,cnf=None,**kwargs):
        if 'command' in kwargs: self.command=kwargs.pop('command')
        return super().configure(cnf,**kwargs)
    config=configure
    def set(self,low,high):
        values=(float(low),float(high))
        if values==(self.low,self.high): return
        self.low,self.high=values; self.draw()
    def hover(self,value): self.over=value; self.draw()
    def extent(self): return self.winfo_height() if self.orient=='vertical' else self.winfo_width()
    def draw(self):
        length=self.extent(); fill=COLORS['subtle'] if self.over else COLORS['border']
        state=(length,self.low,self.high,fill)
        if state==self.thumb_state: return
        self.thumb_state=state
        if self.thumb is None: self.thumb=self.create_rectangle(0,0,0,0,outline='')
        if self.low<=0 and self.high>=1:
            self.itemconfigure(self.thumb,state='hidden'); return
        start=length*self.low; end=min(length,max(start+18,length*self.high))
        if self.orient=='vertical': self.coords(self.thumb,2,start,7,end)
        else: self.coords(self.thumb,start,2,end,7)
        self.itemconfigure(self.thumb,fill=fill,state='normal')
    def press(self,event):
        position=event.y if self.orient=='vertical' else event.x
        fraction=position/max(1,self.extent())
        if not self.low<=fraction<=self.high and self.command:
            self.command('moveto',max(0,min(1,fraction-(self.high-self.low)/2)))
        self.drag_start=(position,self.low)
    def drag(self,event):
        if self.drag_start and self.command:
            position=event.y if self.orient=='vertical' else event.x
            self.command('moveto',max(0,min(1,self.drag_start[1]+(position-self.drag_start[0])/max(1,self.extent()))))

class ScrollPanel(tk.Frame):
    def __init__(self,parent,bg):
        super().__init__(parent,bg=bg)
        self.canvas=tk.Canvas(self,bg=bg,highlightthickness=0,bd=0)
        self.bar=Scrollbar(self,orient='vertical',command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.bar.set)
        self.bar.pack(side='right',fill='y'); self.canvas.pack(fill='both',expand=True)
        self.content=tk.Frame(self.canvas,bg=bg)
        self.item=self.canvas.create_window(0,0,anchor='nw',window=self.content)
        self.content.bind('<Configure>',lambda e:self.canvas.configure(scrollregion=self.canvas.bbox('all')))
        self.canvas.bind('<Configure>',lambda e:self.canvas.itemconfigure(self.item,width=e.width))
        self.canvas.bind('<MouseWheel>',self.wheel)
    def wheel(self,event): self.canvas.yview_scroll(-int(event.delta/120),'units'); return 'break'
    def bind_wheel(self,widget):
        widget.bind('<MouseWheel>',self.wheel)
        for child in widget.winfo_children(): self.bind_wheel(child)
    def clear(self):
        for child in self.content.winfo_children(): child.destroy()
        self.canvas.yview_moveto(0)
