# CogniaCode / Windows x86 / GNU assembler, sintaxis Intel
# Runtime: Compilador/native_runtime.c / ABI cdecl
.intel_syntax noprefix
.section .rdata,"dr"
LC0:
    .byte 100,101,99,105,109,97,108,0
LC1:
    .byte 42,0
LC2:
    .byte 45,0
LC3:
    .byte 62,61,0
LC4:
    .byte 62,0
LC5:
    .byte 89,0
LC6:
    .byte 67,79,78,67,65,84,0
LC7:
    .byte 116,101,120,116,111,0
LC8:
    .byte 77,105,103,117,101,108,0
LC9:
    .byte 67,117,97,100,101,114,110,111,0
LC10:
    .byte 52,0
LC11:
    .byte 50,53,46,48,0
LC12:
    .byte 48,46,49,48,0
LC13:
    .byte 49,48,48,46,48,0
LC14:
    .byte 48,0
LC15:
    .byte 82,69,83,85,77,69,78,32,68,69,32,67,79,77,80,82,65,0
LC16:
    .byte 67,108,105,101,110,116,101,58,32,0
LC17:
    .byte 80,114,111,100,117,99,116,111,58,32,0
LC18:
    .byte 67,97,110,116,105,100,97,100,58,32,0
LC19:
    .byte 83,117,98,116,111,116,97,108,58,32,0
LC20:
    .byte 68,101,115,99,117,101,110,116,111,58,32,0
LC21:
    .byte 84,111,116,97,108,58,32,0
LC22:
    .byte 67,97,109,98,105,111,58,32,0
LC23:
    .byte 67,111,109,112,114,97,32,118,97,108,105,100,97,58,32,0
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
v8:
    .space 4
v9:
    .space 4
v10:
    .space 4
v11:
    .space 4
v12:
    .space 4
v13:
    .space 4
v14:
    .space 4
v15:
    .space 4
v16:
    .space 4
v17:
    .space 4
v18:
    .space 4
v19:
    .space 4
v20:
    .space 4
v21:
    .space 4
v22:
    .space 4
v23:
    .space 4
v24:
    .space 4
v25:
    .space 4
v26:
    .space 4
v27:
    .space 4
v28:
    .space 4
v29:
    .space 4
v30:
    .space 4
v31:
    .space 4
v32:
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
c_const_6:
    .space 4
c_const_7:
    .space 4
c_const_8:
    .space 4
c_const_9:
    .space 4
c_const_10:
    .space 4
c_const_11:
    .space 4
c_const_12:
    .space 4
c_const_13:
    .space 4
c_const_14:
    .space 4
c_const_15:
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
    mov eax, OFFSET FLAT:LC8
    mov DWORD PTR [esp+0], eax
    call _cog_text
    add esp, 16
    mov DWORD PTR [c_const_0], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC9
    mov DWORD PTR [esp+0], eax
    call _cog_text
    add esp, 16
    mov DWORD PTR [c_const_1], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC10
    mov DWORD PTR [esp+0], eax
    call _cog_int_literal
    add esp, 16
    mov DWORD PTR [c_const_2], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC11
    mov DWORD PTR [esp+0], eax
    call _cog_float_literal
    add esp, 16
    mov DWORD PTR [c_const_3], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC12
    mov DWORD PTR [esp+0], eax
    call _cog_float_literal
    add esp, 16
    mov DWORD PTR [c_const_4], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC13
    mov DWORD PTR [esp+0], eax
    call _cog_float_literal
    add esp, 16
    mov DWORD PTR [c_const_5], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC14
    mov DWORD PTR [esp+0], eax
    call _cog_int_literal
    add esp, 16
    mov DWORD PTR [c_const_6], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC15
    mov DWORD PTR [esp+0], eax
    call _cog_text
    add esp, 16
    mov DWORD PTR [c_const_7], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC16
    mov DWORD PTR [esp+0], eax
    call _cog_text
    add esp, 16
    mov DWORD PTR [c_const_8], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC17
    mov DWORD PTR [esp+0], eax
    call _cog_text
    add esp, 16
    mov DWORD PTR [c_const_9], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC18
    mov DWORD PTR [esp+0], eax
    call _cog_text
    add esp, 16
    mov DWORD PTR [c_const_10], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC19
    mov DWORD PTR [esp+0], eax
    call _cog_text
    add esp, 16
    mov DWORD PTR [c_const_11], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC20
    mov DWORD PTR [esp+0], eax
    call _cog_text
    add esp, 16
    mov DWORD PTR [c_const_12], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC21
    mov DWORD PTR [esp+0], eax
    call _cog_text
    add esp, 16
    mov DWORD PTR [c_const_13], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC22
    mov DWORD PTR [esp+0], eax
    call _cog_text
    add esp, 16
    mov DWORD PTR [c_const_14], eax
    sub esp, 16
    mov eax, OFFSET FLAT:LC23
    mov DWORD PTR [esp+0], eax
    call _cog_text
    add esp, 16
    mov DWORD PTR [c_const_15], eax
    # IR 1 / linea 2 / DECL
    sub esp, 16
    mov eax, 2
    mov DWORD PTR [esp+0], eax
    mov eax, 7
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    call _cog_uninit
    mov DWORD PTR [v0], eax
    # IR 2 / linea 2 / ASSIGN
    sub esp, 16
    mov eax, 2
    mov DWORD PTR [esp+0], eax
    mov eax, 7
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    mov eax, DWORD PTR [c_const_0]
    mov DWORD PTR [v0], eax
    # IR 3 / linea 3 / DECL
    sub esp, 16
    mov eax, 3
    mov DWORD PTR [esp+0], eax
    mov eax, 7
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    call _cog_uninit
    mov DWORD PTR [v1], eax
    # IR 4 / linea 3 / ASSIGN
    sub esp, 16
    mov eax, 3
    mov DWORD PTR [esp+0], eax
    mov eax, 7
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    mov eax, DWORD PTR [c_const_1]
    mov DWORD PTR [v1], eax
    # IR 5 / linea 4 / DECL
    sub esp, 16
    mov eax, 4
    mov DWORD PTR [esp+0], eax
    mov eax, 8
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    call _cog_uninit
    mov DWORD PTR [v2], eax
    # IR 6 / linea 4 / ASSIGN
    sub esp, 16
    mov eax, 4
    mov DWORD PTR [esp+0], eax
    mov eax, 8
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    mov eax, DWORD PTR [c_const_2]
    mov DWORD PTR [v2], eax
    # IR 7 / linea 5 / DECL
    sub esp, 16
    mov eax, 5
    mov DWORD PTR [esp+0], eax
    mov eax, 9
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    call _cog_uninit
    mov DWORD PTR [v3], eax
    # IR 8 / linea 5 / ASSIGN
    sub esp, 16
    mov eax, 5
    mov DWORD PTR [esp+0], eax
    mov eax, 9
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    mov eax, DWORD PTR [c_const_3]
    mov DWORD PTR [v3], eax
    # IR 9 / linea 6 / DECL
    sub esp, 16
    mov eax, 6
    mov DWORD PTR [esp+0], eax
    mov eax, 9
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    call _cog_uninit
    mov DWORD PTR [v4], eax
    # IR 10 / linea 6 / CAST_decimal
    sub esp, 16
    mov eax, 6
    mov DWORD PTR [esp+0], eax
    mov eax, 29
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC0
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [v2]
    mov DWORD PTR [esp+4], eax
    call _cog_cast
    add esp, 16
    mov DWORD PTR [v5], eax
    # IR 11 / linea 6 / *
    sub esp, 16
    mov eax, 6
    mov DWORD PTR [esp+0], eax
    mov eax, 29
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC1
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [v5]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [v3]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v6], eax
    # IR 12 / linea 6 / ASSIGN
    sub esp, 16
    mov eax, 6
    mov DWORD PTR [esp+0], eax
    mov eax, 9
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    mov eax, DWORD PTR [v6]
    mov DWORD PTR [v4], eax
    # IR 13 / linea 7 / DECL
    sub esp, 16
    mov eax, 7
    mov DWORD PTR [esp+0], eax
    mov eax, 9
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    call _cog_uninit
    mov DWORD PTR [v7], eax
    # IR 14 / linea 7 / *
    sub esp, 16
    mov eax, 7
    mov DWORD PTR [esp+0], eax
    mov eax, 30
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC1
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [v4]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [c_const_4]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v8], eax
    # IR 15 / linea 7 / ASSIGN
    sub esp, 16
    mov eax, 7
    mov DWORD PTR [esp+0], eax
    mov eax, 9
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    mov eax, DWORD PTR [v8]
    mov DWORD PTR [v7], eax
    # IR 16 / linea 8 / DECL
    sub esp, 16
    mov eax, 8
    mov DWORD PTR [esp+0], eax
    mov eax, 9
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    call _cog_uninit
    mov DWORD PTR [v9], eax
    # IR 17 / linea 8 / -
    sub esp, 16
    mov eax, 8
    mov DWORD PTR [esp+0], eax
    mov eax, 26
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC2
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [v4]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [v7]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v10], eax
    # IR 18 / linea 8 / ASSIGN
    sub esp, 16
    mov eax, 8
    mov DWORD PTR [esp+0], eax
    mov eax, 9
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    mov eax, DWORD PTR [v10]
    mov DWORD PTR [v9], eax
    # IR 19 / linea 9 / DECL
    sub esp, 16
    mov eax, 9
    mov DWORD PTR [esp+0], eax
    mov eax, 9
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    call _cog_uninit
    mov DWORD PTR [v11], eax
    # IR 20 / linea 9 / ASSIGN
    sub esp, 16
    mov eax, 9
    mov DWORD PTR [esp+0], eax
    mov eax, 9
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    mov eax, DWORD PTR [c_const_5]
    mov DWORD PTR [v11], eax
    # IR 21 / linea 10 / DECL
    sub esp, 16
    mov eax, 10
    mov DWORD PTR [esp+0], eax
    mov eax, 9
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    call _cog_uninit
    mov DWORD PTR [v12], eax
    # IR 22 / linea 10 / -
    sub esp, 16
    mov eax, 10
    mov DWORD PTR [esp+0], eax
    mov eax, 23
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC2
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [v11]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [v9]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v13], eax
    # IR 23 / linea 10 / ASSIGN
    sub esp, 16
    mov eax, 10
    mov DWORD PTR [esp+0], eax
    mov eax, 9
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    mov eax, DWORD PTR [v13]
    mov DWORD PTR [v12], eax
    # IR 24 / linea 11 / DECL
    sub esp, 16
    mov eax, 11
    mov DWORD PTR [esp+0], eax
    mov eax, 8
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    call _cog_uninit
    mov DWORD PTR [v14], eax
    # IR 25 / linea 11 / >=
    sub esp, 16
    mov eax, 11
    mov DWORD PTR [esp+0], eax
    mov eax, 30
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC3
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [v11]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [v9]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v15], eax
    # IR 26 / linea 11 / ASSIGN
    sub esp, 16
    mov eax, 11
    mov DWORD PTR [esp+0], eax
    mov eax, 8
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    mov eax, DWORD PTR [v15]
    mov DWORD PTR [v14], eax
    # IR 27 / linea 12 / DECL
    sub esp, 16
    mov eax, 12
    mov DWORD PTR [esp+0], eax
    mov eax, 8
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    call _cog_uninit
    mov DWORD PTR [v16], eax
    # IR 28 / linea 12 / >
    sub esp, 16
    mov eax, 12
    mov DWORD PTR [esp+0], eax
    mov eax, 32
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC4
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [v2]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [c_const_6]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v17], eax
    # IR 29 / linea 12 / Y
    sub esp, 16
    mov eax, 12
    mov DWORD PTR [esp+0], eax
    mov eax, 36
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC5
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [v17]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [v14]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v18], eax
    # IR 30 / linea 12 / ASSIGN
    sub esp, 16
    mov eax, 12
    mov DWORD PTR [esp+0], eax
    mov eax, 8
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    mov eax, DWORD PTR [v18]
    mov DWORD PTR [v16], eax
    # IR 31 / linea 13 / PRINT
    sub esp, 16
    mov eax, 13
    mov DWORD PTR [esp+0], eax
    mov eax, 1
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, DWORD PTR [c_const_7]
    mov DWORD PTR [esp+0], eax
    call _cog_print
    add esp, 16
    # IR 32 / linea 14 / CONCAT
    sub esp, 16
    mov eax, 14
    mov DWORD PTR [esp+0], eax
    mov eax, 21
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC6
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [c_const_8]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [v0]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v19], eax
    # IR 33 / linea 14 / PRINT
    sub esp, 16
    mov eax, 14
    mov DWORD PTR [esp+0], eax
    mov eax, 1
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, DWORD PTR [v19]
    mov DWORD PTR [esp+0], eax
    call _cog_print
    add esp, 16
    # IR 34 / linea 15 / CONCAT
    sub esp, 16
    mov eax, 15
    mov DWORD PTR [esp+0], eax
    mov eax, 22
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC6
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [c_const_9]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [v1]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v20], eax
    # IR 35 / linea 15 / PRINT
    sub esp, 16
    mov eax, 15
    mov DWORD PTR [esp+0], eax
    mov eax, 1
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, DWORD PTR [v20]
    mov DWORD PTR [esp+0], eax
    call _cog_print
    add esp, 16
    # IR 36 / linea 16 / CAST_texto
    sub esp, 16
    mov eax, 16
    mov DWORD PTR [esp+0], eax
    mov eax, 24
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC7
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [v2]
    mov DWORD PTR [esp+4], eax
    call _cog_cast
    add esp, 16
    mov DWORD PTR [v21], eax
    # IR 37 / linea 16 / CONCAT
    sub esp, 16
    mov eax, 16
    mov DWORD PTR [esp+0], eax
    mov eax, 22
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC6
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [c_const_10]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [v21]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v22], eax
    # IR 38 / linea 16 / PRINT
    sub esp, 16
    mov eax, 16
    mov DWORD PTR [esp+0], eax
    mov eax, 1
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, DWORD PTR [v22]
    mov DWORD PTR [esp+0], eax
    call _cog_print
    add esp, 16
    # IR 39 / linea 17 / CAST_texto
    sub esp, 16
    mov eax, 17
    mov DWORD PTR [esp+0], eax
    mov eax, 24
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC7
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [v4]
    mov DWORD PTR [esp+4], eax
    call _cog_cast
    add esp, 16
    mov DWORD PTR [v23], eax
    # IR 40 / linea 17 / CONCAT
    sub esp, 16
    mov eax, 17
    mov DWORD PTR [esp+0], eax
    mov eax, 22
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC6
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [c_const_11]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [v23]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v24], eax
    # IR 41 / linea 17 / PRINT
    sub esp, 16
    mov eax, 17
    mov DWORD PTR [esp+0], eax
    mov eax, 1
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, DWORD PTR [v24]
    mov DWORD PTR [esp+0], eax
    call _cog_print
    add esp, 16
    # IR 42 / linea 18 / CAST_texto
    sub esp, 16
    mov eax, 18
    mov DWORD PTR [esp+0], eax
    mov eax, 25
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC7
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [v7]
    mov DWORD PTR [esp+4], eax
    call _cog_cast
    add esp, 16
    mov DWORD PTR [v25], eax
    # IR 43 / linea 18 / CONCAT
    sub esp, 16
    mov eax, 18
    mov DWORD PTR [esp+0], eax
    mov eax, 23
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC6
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [c_const_12]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [v25]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v26], eax
    # IR 44 / linea 18 / PRINT
    sub esp, 16
    mov eax, 18
    mov DWORD PTR [esp+0], eax
    mov eax, 1
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, DWORD PTR [v26]
    mov DWORD PTR [esp+0], eax
    call _cog_print
    add esp, 16
    # IR 45 / linea 19 / CAST_texto
    sub esp, 16
    mov eax, 19
    mov DWORD PTR [esp+0], eax
    mov eax, 21
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC7
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [v9]
    mov DWORD PTR [esp+4], eax
    call _cog_cast
    add esp, 16
    mov DWORD PTR [v27], eax
    # IR 46 / linea 19 / CONCAT
    sub esp, 16
    mov eax, 19
    mov DWORD PTR [esp+0], eax
    mov eax, 19
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC6
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [c_const_13]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [v27]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v28], eax
    # IR 47 / linea 19 / PRINT
    sub esp, 16
    mov eax, 19
    mov DWORD PTR [esp+0], eax
    mov eax, 1
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, DWORD PTR [v28]
    mov DWORD PTR [esp+0], eax
    call _cog_print
    add esp, 16
    # IR 48 / linea 20 / CAST_texto
    sub esp, 16
    mov eax, 20
    mov DWORD PTR [esp+0], eax
    mov eax, 22
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC7
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [v12]
    mov DWORD PTR [esp+4], eax
    call _cog_cast
    add esp, 16
    mov DWORD PTR [v29], eax
    # IR 49 / linea 20 / CONCAT
    sub esp, 16
    mov eax, 20
    mov DWORD PTR [esp+0], eax
    mov eax, 20
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC6
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [c_const_14]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [v29]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v30], eax
    # IR 50 / linea 20 / PRINT
    sub esp, 16
    mov eax, 20
    mov DWORD PTR [esp+0], eax
    mov eax, 1
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, DWORD PTR [v30]
    mov DWORD PTR [esp+0], eax
    call _cog_print
    add esp, 16
    # IR 51 / linea 21 / CAST_texto
    sub esp, 16
    mov eax, 21
    mov DWORD PTR [esp+0], eax
    mov eax, 29
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC7
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [v16]
    mov DWORD PTR [esp+4], eax
    call _cog_cast
    add esp, 16
    mov DWORD PTR [v31], eax
    # IR 52 / linea 21 / CONCAT
    sub esp, 16
    mov eax, 21
    mov DWORD PTR [esp+0], eax
    mov eax, 27
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, OFFSET FLAT:LC6
    mov DWORD PTR [esp+0], eax
    mov eax, DWORD PTR [c_const_15]
    mov DWORD PTR [esp+4], eax
    mov eax, DWORD PTR [v31]
    mov DWORD PTR [esp+8], eax
    call _cog_binary
    add esp, 16
    mov DWORD PTR [v32], eax
    # IR 53 / linea 21 / PRINT
    sub esp, 16
    mov eax, 21
    mov DWORD PTR [esp+0], eax
    mov eax, 1
    mov DWORD PTR [esp+4], eax
    call _cog_location
    add esp, 16
    sub esp, 16
    mov eax, DWORD PTR [v32]
    mov DWORD PTR [esp+0], eax
    call _cog_print
    add esp, 16
    xor eax, eax
    mov esp, ebp
    pop ebp
    ret
