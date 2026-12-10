"""Capture only this application's client window, never the desktop."""
import ctypes
from ctypes import wintypes as W
import struct

def capture(root,path):
    u=ctypes.windll.user32;g=ctypes.windll.gdi32
    u.GetParent.argtypes=[W.HWND];u.GetParent.restype=W.HWND
    u.GetDC.argtypes=[W.HWND];u.GetDC.restype=W.HDC
    u.ReleaseDC.argtypes=[W.HWND,W.HDC]
    g.CreateCompatibleDC.argtypes=[W.HDC];g.CreateCompatibleDC.restype=W.HDC
    g.CreateCompatibleBitmap.argtypes=[W.HDC,ctypes.c_int,ctypes.c_int];g.CreateCompatibleBitmap.restype=W.HBITMAP
    g.SelectObject.argtypes=[W.HDC,W.HANDLE];g.SelectObject.restype=W.HANDLE
    g.GetDIBits.argtypes=[W.HDC,W.HBITMAP,W.UINT,W.UINT,ctypes.c_void_p,ctypes.c_void_p,W.UINT]
    g.DeleteObject.argtypes=[W.HANDLE];g.DeleteDC.argtypes=[W.HDC]
    u.PrintWindow.argtypes=[W.HWND,W.HDC,W.UINT]
    root.update_idletasks()
    hwnd=u.GetParent(root.winfo_id());width,height=root.winfo_width(),root.winfo_height()
    dc=u.GetDC(hwnd);memory=g.CreateCompatibleDC(dc);bitmap=g.CreateCompatibleBitmap(dc,width,height);old=g.SelectObject(memory,bitmap)
    try:
        if not u.PrintWindow(hwnd,memory,3):raise RuntimeError('Cannot capture application window')
        header=struct.pack('<IiiHHIIiiII',40,width,-height,1,32,0,width*height*4,0,0,0,0)
        info=ctypes.create_string_buffer(header);pixels=ctypes.create_string_buffer(width*height*4)
        g.SelectObject(memory,old)
        if not g.GetDIBits(memory,bitmap,0,height,pixels,info,0):raise RuntimeError('Cannot read application pixels')
        path.with_suffix('.bmp').write_bytes(struct.pack('<2sIHHI',b'BM',54+len(pixels),0,0,54)+header+pixels.raw)
    finally:
        g.DeleteObject(bitmap);g.DeleteDC(memory);u.ReleaseDC(hwnd,dc)
