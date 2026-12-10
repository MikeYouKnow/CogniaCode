#define UNICODE
#define _UNICODE
#include <windows.h>
#include <wchar.h>
#include <stdio.h>

int WINAPI WinMain(HINSTANCE h,HINSTANCE prev,LPSTR args,int show) {
    wchar_t base[32768],python[32768],home[32768],code[32768],gcc[32768],tcl[32768],tk[32768],command[32768],path[32768];
    DWORD n=GetModuleFileNameW(NULL,base,32768);
    if(!n || n>=32768)return 1;
    wchar_t *slash=wcsrchr(base,L'\\');if(!slash)return 1;*slash=0;
    _snwprintf(home,32768,L"%ls\\Runtime\\Python",base);
    _snwprintf(python,32768,L"%ls\\pythonw.exe",home);
    _snwprintf(code,32768,L"%ls\\Codigo_fuente",base);
    _snwprintf(gcc,32768,L"%ls\\Herramientas\\MinGW\\bin\\gcc.exe",base);
    _snwprintf(tcl,32768,L"%ls\\tcl\\tcl8.6",home);
    _snwprintf(tk,32768,L"%ls\\tcl\\tk8.6",home);
    if(GetFileAttributesW(python)==INVALID_FILE_ATTRIBUTES || GetFileAttributesW(code)==INVALID_FILE_ATTRIBUTES) {
        MessageBoxW(NULL,L"Extrae todo el ZIP antes de abrir CogniaCode. Mantén juntas las carpetas Codigo_fuente, Runtime y Herramientas.",L"CogniaCode",MB_OK|MB_ICONERROR);return 2;
    }
    SetEnvironmentVariableW(L"PYTHONHOME",home);
    SetEnvironmentVariableW(L"PYTHONPATH",code);
    SetEnvironmentVariableW(L"PYTHONNOUSERSITE",L"1");
    SetEnvironmentVariableW(L"PYTHONDONTWRITEBYTECODE",L"1");
    SetEnvironmentVariableW(L"TCL_LIBRARY",tcl);SetEnvironmentVariableW(L"TK_LIBRARY",tk);
    SetEnvironmentVariableW(L"COGNIACODE_GCC",gcc);
    const wchar_t *external[]={L"GCC_EXEC_PREFIX",L"COMPILER_PATH",L"LIBRARY_PATH",L"CPATH",L"C_INCLUDE_PATH",L"CPLUS_INCLUDE_PATH",L"OBJC_INCLUDE_PATH",NULL};
    for(int i=0;external[i];++i)SetEnvironmentVariableW(external[i],NULL);
    wchar_t system[32768];GetSystemDirectoryW(system,32768);
    _snwprintf(path,32768,L"%ls;%ls\\DLLs;%ls\\Herramientas\\MinGW\\bin;%ls",home,home,base,system);
    SetEnvironmentVariableW(L"PATH",path);
    _snwprintf(command,32768,L"\"%ls\" \"%ls\\main.py\" --gui",python,code);
    STARTUPINFOW si={0};PROCESS_INFORMATION pi={0};si.cb=sizeof(si);
    if(!CreateProcessW(python,command,NULL,NULL,FALSE,0,NULL,base,&si,&pi)) {
        wchar_t message[256];_snwprintf(message,256,L"No se pudo abrir CogniaCode (error %lu). Verifica que el ZIP esté extraído por completo y que Windows sea de 64 bits.",GetLastError());
        MessageBoxW(NULL,message,L"CogniaCode",MB_OK|MB_ICONERROR);return 3;
    }
    CloseHandle(pi.hThread);CloseHandle(pi.hProcess);return 0;
}
