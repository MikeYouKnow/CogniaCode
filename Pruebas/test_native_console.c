/* Prueba del modo interactivo sin depender de una consola visible. */
#include <windows.h>
#include <wchar.h>
#include <assert.h>
#include <stdio.h>
static DWORD process_count=1;
static int input_console=1,output_console=1,reads=0;
static wchar_t messages[4096];
static DWORD WINAPI test_processes(LPDWORD ids,DWORD size) { return process_count; }
static BOOL WINAPI test_mode(HANDLE handle,LPDWORD mode) {
    *mode=0;
    return handle==GetStdHandle(STD_INPUT_HANDLE)?input_console:output_console;
}
static BOOL WINAPI test_write(HANDLE h,const VOID *s,DWORD size,LPDWORD written,LPVOID r) {
    wcsncat(messages,(const wchar_t*)s,size);*written=size;return TRUE;
}
static BOOL WINAPI test_read(HANDLE h,LPVOID b,DWORD size,LPDWORD read,LPVOID r) {
    reads++;*((wchar_t*)b)=L'\r';*read=1;return TRUE;
}
static BOOL WINAPI test_set_mode(HANDLE h,DWORD m) {return TRUE;}
static BOOL WINAPI test_flush(HANDLE h) {return TRUE;}
static BOOL WINAPI test_title(LPCWSTR title) {return TRUE;}
#define GetConsoleProcessList test_processes
#define GetConsoleMode test_mode
#define WriteConsoleW test_write
#define ReadConsoleW test_read
#define SetConsoleMode test_set_mode
#define FlushConsoleInputBuffer test_flush
#define SetConsoleTitleW test_title
#include "../Compilador/native_runtime.c"
int main(void) {
    cog_init();assert(standalone_console && wcsstr(messages,L"Salida del programa"));
    printed_lines=1;finish_console();assert(reads==1 && wcsstr(messages,L"completada"));
    messages[0]=0;runtime_failed=1;finish_console();
    assert(reads==2 && wcsstr(messages,L"detenida por un error") && !wcsstr(messages,L"completada"));
    messages[0]=0;runtime_failed=0;printed_lines=0;finish_console();
    assert(reads==3 && wcsstr(messages,L"no produjo salida"));
    messages[0]=0;process_count=2;cog_init();finish_console();
    assert(!standalone_console && reads==3 && !messages[0]);
    process_count=1;input_console=0;cog_init();finish_console();assert(!standalone_console && reads==3);
    input_console=1;output_console=0;cog_init();finish_console();assert(!standalone_console && reads==3);
    output_console=1;process_count=0;cog_init();finish_console();assert(!standalone_console && reads==3);
    puts("Consola propia, errores, sin salida, consola compartida y redireccion: OK");
    return 0;
}
