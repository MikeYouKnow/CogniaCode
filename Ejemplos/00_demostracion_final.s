# CogniaCode / Windows x86 / GNU assembler, sintaxis Intel
# Runtime: Compilador/native_runtime.c / ABI cdecl
.intel_syntax noprefix
.section .rdata,"dr"
LC0:
    .byte 116,101,120,116,111,0
LC1:
    .byte 67,79,78,67,65,84,0
LC2:
    .byte 49,52,0
LC3:
    .byte 50,46,53,0
LC4:
    .byte 72,111,108,97,32,67,111,103,110,105,97,67,111,100,101,0
LC5:
    .byte 82,101,115,117,108,116,97,100,111,58,32,0
LC6:
    .byte 77,105,116,97,100,58,32,0
.bss
.align 4
v0:
    .space 4
v1:
    .space 4
v2:
    .space 4
v3:
    .space 4
v4:
    .space 4
v5:
    .space 4
v6:
    .space 4
v7:
    .space 4
c_const_0:
    .space 4
c_const_1:
    .space 4
c_const_2:
    .space 4
c_const_3:
    .space 4
c_const_4:
    .space 4
c_const_5:
    .space 4
.text
.globl _main
_main:
    push ebp
    mov ebp, esp
    and esp, -16
    call ___main
    call _cog_init
    sub esp, 16
    mov eax, OFFSET FLAT:LC2
    mov DWORD PTR [esp+0], eax
    call _cog_int_literal
    add esp, 16
    mov DWORD PTR [c_const_0], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC3
    mov DWORD PTR [esp+0], eax
    call _cog_float_literal
    add esp, 16
    mov DWORD PTR [c_const_1], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC4
    mov DWORD PTR [esp+0], eax
    call _cog_text
    add esp, 16
    mov DWORD PTR [c_const_2], eax
    sub esp, 16
    mov eax, 1
    mov DWORD PTR [esp+0], eax
    call _cog_bool
    add esp, 16
    mov DWORD PTR [c_const_3], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC5
    mov DWORD PTR [esp+0], eax
    call _cog_text
    add esp, 16
    mov DWORD PTR [c_const_4], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC6
    mov DWORD PTR [esp+0], eax
    call _cog_text
    add esp, 16
    mov DWORD PTR [c_const_5], eax
    # IR 1 / linea 2 / DECL
    sub esp, 16
    mov eax, 2
    mov DWORD PTR [esp+0], eax
    mov eax, 8
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    call _cog_uninit
    mov DWORD PTR [v0], eax
    # IR 2 / linea 2 / ASSIGN
    sub esp, 16
    mov eax, 2
    mov DWORD PTR [esp+0], eax
    mov eax, 8
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    mov eax, DWORD PTR [c_const_0]
    mov DWORD PTR [v0], eax
    # IR 3 / linea 3 / DECL
    sub esp, 16
    mov eax, 3
    mov DWORD PTR [esp+0], eax
    mov eax, 9
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    call _cog_uninit
    mov DWORD PTR [v1], eax
    # IR 4 / linea 3 / ASSIGN
    sub esp, 16
    mov eax, 3
    mov DWORD PTR [esp+0], eax
    mov eax, 9
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    mov eax, DWORD PTR [c_const_1]
    mov DWORD PTR [v1], eax
    # IR 5 / linea 4 / DECL
    sub esp, 16
    mov eax, 4
    mov DWORD PTR [esp+0], eax
    mov eax, 7
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    call _cog_uninit
    mov DWORD PTR [v2], eax
    # IR 6 / linea 4 / ASSIGN
    sub esp, 16
    mov eax, 4
    mov DWORD PTR [esp+0], eax
    mov eax, 7
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    mov eax, DWORD PTR [c_const_2]
    mov DWORD PTR [v2], eax
    # IR 7 / linea 5 / DECL
    sub esp, 16
    mov eax, 5
    mov DWORD PTR [esp+0], eax
    mov eax, 8
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    call _cog_uninit
    mov DWORD PTR [v3], eax
    # IR 8 / linea 5 / ASSIGN
    sub esp, 16
    mov eax, 5
    mov DWORD PTR [esp+0], eax
    mov eax, 8
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    mov eax, DWORD PTR [c_const_3]
    mov DWORD PTR [v3], eax
    # IR 9 / linea 6 / PRINT
    sub esp, 16
    mov eax, 6
    mov DWORD PTR [esp+0], eax
    mov eax, 1
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, DWORD PTR [v2]
    mov DWORD PTR [esp+0], eax
    call _cog_print
    add esp, 16
    # IR 10 / linea 7 / CAST_texto
    sub esp, 16
    mov eax, 7
    mov DWORD PTR [esp+0], eax
    mov eax, 25
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC0
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [v0]
    mov DWORD PTR [esp+4], eax
    call _cog_cast
    add esp, 16
    mov DWORD PTR [v4], eax
    # IR 11 / linea 7 / CONCAT
    sub esp, 16
    mov eax, 7
    mov DWORD PTR [esp+0], eax
    mov eax, 23
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC1
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [c_const_4]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [v4]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v5], eax
    # IR 12 / linea 7 / PRINT
    sub esp, 16
    mov eax, 7
    mov DWORD PTR [esp+0], eax
    mov eax, 1
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, DWORD PTR [v5]
    mov DWORD PTR [esp+0], eax
    call _cog_print
    add esp, 16
    # IR 13 / linea 8 / CAST_texto
    sub esp, 16
    mov eax, 8
    mov DWORD PTR [esp+0], eax
    mov eax, 21
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC0
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [v1]
    mov DWORD PTR [esp+4], eax
    call _cog_cast
    add esp, 16
    mov DWORD PTR [v6], eax
    # IR 14 / linea 8 / CONCAT
    sub esp, 16
    mov eax, 8
    mov DWORD PTR [esp+0], eax
    mov eax, 19
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC1
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [c_const_5]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [v6]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v7], eax
    # IR 15 / linea 8 / PRINT
    sub esp, 16
    mov eax, 8
    mov DWORD PTR [esp+0], eax
    mov eax, 1
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, DWORD PTR [v7]
    mov DWORD PTR [esp+0], eax
    call _cog_print
    add esp, 16
    # IR 16 / linea 9 / PRINT
    sub esp, 16
    mov eax, 9
    mov DWORD PTR [esp+0], eax
    mov eax, 1
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, DWORD PTR [v3]
    mov DWORD PTR [esp+0], eax
    call _cog_print
    add esp, 16
    xor eax, eax
    mov esp, ebp
    pop ebp
    ret
