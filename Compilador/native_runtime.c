/* Biblioteca de ejecucion de CogniaCode. El programa se genera directamente en .s.
   Destino: Windows x86 / MinGW; enteros int64, decimales IEEE-754 double. */
#define __USE_MINGW_ANSI_STDIO 1
#ifndef _WIN32_WINNT
#define _WIN32_WINNT 0x0501
#endif
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <limits.h>
#include <math.h>
#include <errno.h>
#include <locale.h>
#include <windows.h>
#include <wchar.h>

typedef struct Val { int tag; long long i; double d; char *s; struct Val *next; } Val;
enum { CV_UNINIT, CV_INT, CV_FLOAT, CV_TEXT, CV_BOOL };
static Val *pool=NULL;
static int src_line=0,src_col=0;
static int standalone_console=0,runtime_failed=0,printed_lines=0;
static void console_message(const wchar_t *message) {
    DWORD written;
    WriteConsoleW(GetStdHandle(STD_OUTPUT_HANDLE),message,(DWORD)wcslen(message),&written,NULL);
}
static void finish_console(void) {
    if(!standalone_console)return;
    fflush(stdout);fflush(stderr);
    console_message(runtime_failed
        ? L"\r\nEjecuci\u00f3n detenida por un error.\r\n"
        : L"\r\nEjecuci\u00f3n completada.\r\n");
    if(!runtime_failed && !printed_lines)
        console_message(L"El programa no produjo salida de texto.\r\n");
    console_message(L"Presiona Enter para cerrar esta ventana...");
    HANDLE input=GetStdHandle(STD_INPUT_HANDLE);
    DWORD mode,read;
    if(GetConsoleMode(input,&mode)) {
        SetConsoleMode(input,mode|ENABLE_LINE_INPUT|ENABLE_ECHO_INPUT|ENABLE_PROCESSED_INPUT);
        FlushConsoleInputBuffer(input);
        wchar_t buffer[2];
        ReadConsoleW(input,buffer,2,&read,NULL);
        SetConsoleMode(input,mode);
    }
}
static void die(const char *code,const char *message) {
    runtime_failed=1;
    fflush(stdout);
    fprintf(stderr,"Linea %d, columna %d | %s: %s\n",src_line,src_col,code,message);
    exit(1);
}
static void cleanup(void) {
    while(pool) { Val *p=pool; pool=p->next; free(p->s); free(p); }
}
void cog_init(void) {
    setlocale(LC_NUMERIC,"C"); SetConsoleOutputCP(CP_UTF8);
    DWORD processes[2],input_mode,output_mode;
    /* Una consola propia (doble clic): conservar resultados hasta Enter.
       Consola compartida, pipes y ejecucion desde el IDE: terminar normalmente. */
    standalone_console=GetConsoleProcessList(processes,2)==1
        && GetConsoleMode(GetStdHandle(STD_INPUT_HANDLE),&input_mode)
        && GetConsoleMode(GetStdHandle(STD_OUTPUT_HANDLE),&output_mode);
    if(standalone_console) {
        SetConsoleTitleW(L"CogniaCode - Resultado del programa");
        console_message(L"CogniaCode\r\nSalida del programa\r\n------------------------------\r\n");
        atexit(finish_console);
    }
    atexit(cleanup);
}
void cog_location(int line,int col) { src_line=line;src_col=col; }
static Val *alloc(int tag) {
    Val *v=(Val*)calloc(1,sizeof(Val));
    if(!v) die("R_MEMORIA","Memoria insuficiente.");
    v->tag=tag;v->next=pool;pool=v;return v;
}
static int chars(const char *s) {
    int n=0; for(;*s;s++) if(((unsigned char)*s&0xc0)!=0x80)n++; return n;
}
Val *cog_uninit(void) { return alloc(CV_UNINIT); }
Val *cog_read(Val *v) { if(!v || v->tag==CV_UNINIT)die("R_EJECUCION","Variable sin inicializar.");return v; }
static Val *integer(long long x) { Val *v=alloc(CV_INT);v->i=x;return v; }
static Val *decimal(double x) {
    if(!isfinite(x))die("R_EJECUCION","Resultado numerico fuera del rango permitido.");
    Val *v=alloc(CV_FLOAT);v->d=x;return v;
}
Val *cog_bool(int x) { Val *v=alloc(CV_BOOL);v->i=!!x;return v; }
Val *cog_text(const char *s) {
    if(chars(s)>100000)die("R_EJECUCION","Texto demasiado largo.");
    Val *v=alloc(CV_TEXT);v->s=(char*)malloc(strlen(s)+1);
    if(!v->s)die("R_MEMORIA","Memoria insuficiente.");
    strcpy(v->s,s);return v;
}
Val *cog_int_literal(const char *s) {
    char *end;errno=0;long long n=strtoll(s,&end,10);
    if(errno==ERANGE || *end)die("R_DESBORDAMIENTO","Entero fuera del rango nativo de 64 bits.");
    return integer(n);
}
Val *cog_float_literal(const char *s) {
    char *end;double d=strtod(s,&end);
    if(*end)die("R_EJECUCION","Literal decimal no valido.");return decimal(d);
}
static double number(Val *v) { cog_read(v); return v->tag==CV_FLOAT?v->d:(double)v->i; }
static void float_text(double d,char *buf,size_t size) {
    /* Menor precision decimal que conserva el mismo double al releerlo. */
    if(d==0) { snprintf(buf,size,signbit(d)?"-0.0":"0.0");return; }
    int p;char test[128],sci[128];
    for(p=1;p<17;p++) { snprintf(test,sizeof(test),"%.*g",p,d);if(strtod(test,NULL)==d)break; }
    snprintf(sci,sizeof(sci),"%.*e",p-1,d);
    char *e=strchr(sci,'e');int exp=atoi(e+1);
    if(exp < -4 || exp >= 16) {
        *e=0;snprintf(buf,size,"%se%+03d",sci,exp);
    } else {
        int decimals=p-exp-1;if(decimals<1)decimals=1;
        snprintf(buf,size,"%.*f",decimals,d);
    }
}
static const char *text(Val *v,char *buf,size_t size) {
    cog_read(v);
    if(v->tag==CV_TEXT)return v->s;
    if(v->tag==CV_BOOL)return v->i?"verdadero":"falso";
    if(v->tag==CV_FLOAT)float_text(v->d,buf,size);
    else snprintf(buf,size,"%lld",v->i);
    return buf;
}
void cog_print(Val *v) { char buf[512];fputs(text(v,buf,sizeof(buf)),stdout);fputc('\n',stdout);printed_lines++; }
Val *cog_cast(const char *target,Val *v) {
    cog_read(v);
    if(!strcmp(target,"texto")) { char buf[512];return cog_text(text(v,buf,sizeof(buf))); }
    if(!strcmp(target,"decimal"))return decimal(number(v));
    if(!strcmp(target,"entero")) {
        if(v->tag==CV_INT)return v;
        double d=number(v);
        if(d < -9223372036854775808.0 || d >= 9223372036854775808.0)
            die("R_DESBORDAMIENTO","Conversion fuera del rango nativo de 64 bits.");
        return integer((long long)d);
    }
    if(!strcmp(target,"caracter"))return v;
    if(!strcmp(target,"logico"))return cog_bool(v->i!=0);
    die("R_EJECUCION","Conversion desconocida.");return NULL;
}
Val *cog_unary(const char *op,Val *v) {
    cog_read(v);
    if(!strcmp(op,"NO"))return cog_bool(!v->i);
    if(!strcmp(op,"POS"))return v;
    if(v->tag==CV_FLOAT)return decimal(-v->d);
    if(v->i==LLONG_MIN)die("R_DESBORDAMIENTO","Negacion fuera del rango nativo de 64 bits.");
    return integer(-v->i);
}
Val *cog_binary(const char *op,Val *a,Val *b) {
    cog_read(a);cog_read(b);
    if(!strcmp(op,"CONCAT")) {
        size_t n=strlen(a->s)+strlen(b->s)+1;char *s=(char*)malloc(n);
        if(!s)die("R_MEMORIA","Memoria insuficiente.");
        strcpy(s,a->s);strcat(s,b->s);Val *v=cog_text(s);free(s);return v;
    }
    if(!strcmp(op,"Y"))return cog_bool(a->i && b->i);
    if(!strcmp(op,"O"))return cog_bool(a->i || b->i);
    if(!strcmp(op,"==") || !strcmp(op,"!=") || !strcmp(op,"<") || !strcmp(op,">") || !strcmp(op,"<=") || !strcmp(op,">=")) {
        int c;
        if(a->tag==CV_TEXT && b->tag==CV_TEXT)c=strcmp(a->s,b->s);
        else if(a->tag!=CV_FLOAT && b->tag!=CV_FLOAT)c=(a->i>b->i)-(a->i<b->i);
        else { double x=number(a),y=number(b);c=(x>y)-(x<y); }
        int yes=!strcmp(op,"==")?c==0:!strcmp(op,"!=")?c!=0:!strcmp(op,"<")?c<0:!strcmp(op,">")?c>0:!strcmp(op,"<=")?c<=0:c>=0;
        return cog_bool(yes);
    }
    if(!strcmp(op,"/") || a->tag==CV_FLOAT || b->tag==CV_FLOAT) {
        double x=number(a),y=number(b),z;
        if(!strcmp(op,"/")) { if(y==0)die("R_DIVISION_CERO","No se puede dividir entre cero.");z=x/y; }
        else z=!strcmp(op,"+")?x+y:!strcmp(op,"-")?x-y:x*y;
        return decimal(z);
    }
    long long z;int overflow;
    if(!strcmp(op,"+"))overflow=__builtin_add_overflow(a->i,b->i,&z);
    else if(!strcmp(op,"-"))overflow=__builtin_sub_overflow(a->i,b->i,&z);
    else overflow=__builtin_mul_overflow(a->i,b->i,&z);
    if(overflow)die("R_DESBORDAMIENTO","Operacion fuera del rango nativo de 64 bits.");
    return integer(z);
}
