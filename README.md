# CogniaCode

Compilador educativo con interfaz gráfica para un lenguaje propio en español. Permite escribir programas `.cog`, inspeccionar las etapas de compilación, optimizar código intermedio y generar ejecutables de consola para Windows.

![Interfaz de CogniaCode](Pruebas/capturas/05_interfaz.png)

## Descargar la aplicación

La [versión portátil para Windows de 64 bits](https://github.com/MikeYouKnow/CogniaCode/releases/latest) incluye Python, Tk y MinGW. Descarga el ZIP de la publicación, extrae **todo su contenido** y abre `CogniaCode.exe`. Mantén juntas las carpetas del paquete; no requiere instalar Python ni GCC por separado.

El archivo automático «Source code» de GitHub contiene únicamente este repositorio; para abrir la aplicación sin instalar dependencias, utiliza el archivo `CogniaCode_Portable_Windows_64bits.zip` de la publicación.

## Ejecutar desde el código fuente

Necesitas Python 3.10 o posterior con Tkinter. La aplicación usa la biblioteca estándar de Python.

```bash
python main.py --gui
```

En Windows también puedes abrir `iniciar.bat`. Para construir ejecutables nuevos necesitas **GCC MinGW de 32 bits** (`mingw32` o `i686-w64-mingw32`), disponible en `PATH`, mediante la variable `COGNIACODE_GCC` o con la opción `--gcc`. El análisis, la optimización y la exportación de ensamblador funcionan sin GCC.

## Funcionalidades

- Análisis léxico con tokens y posiciones; análisis sintáctico con árbol de sintaxis; análisis semántico con reglas de tipos y tabla de símbolos.
- Código intermedio mediante cuádruplos tipados y exportación JSON `.cogir`.
- Optimización mediante plegado de constantes y propagación de constantes en temporales.
- Ejecución del código intermedio desde **F5** y visualización de resultados en Consola.
- Generación directa de ensamblador GNU con sintaxis Intel, destino Windows x86 de 32 bits, y enlace con una biblioteca de ejecución escrita en C.
- Generación y ejecución de programas `.exe`, con resultados en la pestaña Ejecutable. Al abrir un ejecutable generado con doble clic, su consola espera Enter antes de cerrar.
- Varios documentos, abrir y guardar `.cog`, panel lateral plegable, tamaño de letra ajustable y ayuda de errores en español.

## Ejemplo

```text
entero resultado = 2 + 3 * 4;
mostrar("Resultado: " + texto(resultado));
```

Salida: `Resultado: 14`.

Abre `Ejemplos/00_demostracion_final.cog` para una demostración más amplia. Ese programa pasa de 26 cuádruplos originales a 16 optimizados y conserva su salida. `Ejemplos/Pruebas_extensas/` contiene tres programas válidos y dos con errores intencionales.

## Comandos

```bash
python main.py Ejemplos/00_demostracion_final.cog --run
python main.py Ejemplos/00_demostracion_final.cog --ir
python main.py Ejemplos/00_demostracion_final.cog --optimized-ir
python main.py Ejemplos/00_demostracion_final.cog --asm
python main.py Ejemplos/00_demostracion_final.cog --build-exe demo.exe
python main.py Ejemplos/00_demostracion_final.cog --run --no-opt
```

`.cog` es el programa fuente; `.cogir` es la representación intermedia; `.s` es el ensamblador; `.exe` es el programa nativo. F5 ejecuta el intérprete; generar el ejecutable ensambla y enlaza un programa independiente.

## Arquitectura

```text
Fuente .cog → Léxico → Sintáctico (AST) → Semántico
  → Cuádruplos → Optimización → Intérprete → Consola
                             → Ensamblador .s + runtime C → GCC → .exe
```

| Carpeta | Contenido |
| --- | --- |
| `Compilador/` | Analizadores, código intermedio, optimizador, intérprete, generador de ensamblador y biblioteca nativa. |
| `Interfaz/` | Editor, documentos, vistas de resultados y componentes gráficos. |
| `Ejemplos/` | Programas válidos, pruebas de errores y ejemplos extensos. |
| `Pruebas/` | Pruebas reproducibles, resultados y capturas. |
| `Lanzador/` | Código del lanzador incluido en la distribución portátil. |
| `docs/` | Manuales, arquitectura editable, guías y recursos de identidad. |

## Documentación

- [Manual técnico](docs/CogniaCode_Manual_Tecnico.docx).
- [Manual de usuario](docs/CogniaCode_Manual_de_Usuario.docx).
- [Diagrama de arquitectura editable en draw.io](docs/Arquitectura_CogniaCode.drawio) y [vista PNG](docs/Arquitectura_CogniaCode.png).
- [Puntos clave del funcionamiento](docs/CogniaCode_Puntos_clave_del_funcionamiento.pdf).
- [Cinco ejemplos de demostración](docs/CogniaCode_Cinco_ejemplos_demostracion.docx).
- [Optimización y ensamblador](docs/OPTIMIZACION_Y_ENSAMBLADOR.txt).
- [Guía de inicio y controles](INICIAR.txt).

## Pruebas

Desde la raíz del repositorio, con MinGW de 32 bits disponible:

```bash
python Pruebas/test_pipeline.py
python Pruebas/test_limits.py
python Pruebas/test_gui.py
python Pruebas/test_workspace_ui.py
python Pruebas/test_panel_drag.py
```

La batería principal comprueba 30 casos, compara la ejecución original y optimizada y prueba ambos ejecutables nativos cuando el programa compila. La batería de límites añade 15 comprobaciones. Las pruebas gráficas requieren una sesión de escritorio de Windows. Los resultados se escriben en `Pruebas/` y los programas de ejemplo se regeneran durante las pruebas.

## Alcance del lenguaje

Admite declaraciones, asignaciones, expresiones, conversiones explícitas y `mostrar`, con los tipos `entero`, `decimal`, `texto`, `caracter` y `logico`. Se escribe una instrucción por línea, con punto y coma final opcional y comentarios `#`.

El lenguaje no incluye ciclos, condicionales, funciones de usuario ni entrada interactiva. Los operadores `Y` y `O` evalúan ambos operandos. El destino nativo usa enteros de 64 bits, decimales finitos de doble precisión y texto UTF-8 con límites documentados; su rango entero es distinto al del intérprete. Los errores de compilación impiden generar código ejecutable, y los errores de ejecución conservan la salida parcial anterior al fallo.

## Equipo

- Jesús Roel Martínez Cabriales — Project Manager y desarrollo del compilador.
- Miguel Ángel González Espinosa — desarrollo transversal del compilador, interfaz e integración.
- Karla Azaideth Lara Bárcenas — análisis semántico, validación y documentación.
- Cristian Alejandro Flores Santiago — análisis léxico y sintáctico, pruebas e integración.

Proyecto integrador de Lenguajes y Autómatas II y Gestión de Proyectos de Software.
