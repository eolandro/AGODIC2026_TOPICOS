# Tutorial de compilación: 15 x 15 (port Windows / Linux)

Port en **C99 + SDL2** del juego de MS-DOS *"15 x 15"* (NIKITA Ltd. & IFTECH Software AB, 1996).
El código lee los **archivos de datos originales** (`data/puzlib`, `data/puz1.dat`, `data/puz2.dat`, `data/puz3.dat`)
y los incrusta en el ejecutable al compilar. Por eso el resultado es **un solo archivo** que se puede copiar y ejecutar.

Se compila con el mismo `Makefile` y el mismo comando (`make`) en los dos sistemas.

---

## 1. Compilar en Linux

### 1.1 Instalar el compilador y SDL2

| Distribución | Comando |
|---|---|
| Ubuntu / Debian / Mint | `sudo apt install build-essential libsdl2-dev` |
| Fedora | `sudo dnf install gcc make SDL2-devel` |
| Arch / Manjaro | `sudo pacman -S base-devel sdl2` |

### 1.2 Compilar

```bash
cd 15x15-codigo
make
```

### 1.3 Ejecutar

```bash
./15x15
```

---

## 2. Compilar en Windows (64 o 32 bits) con MSYS2

### 2.1 Instalar MSYS2
1. Descargar el instalador de <https://www.msys2.org> y ejecutarlo con las opciones por defecto (`C:\msys64`).
2. Abrir desde el menú Inicio la terminal **"MSYS2 MINGW64"** (para 64 bits).
   Para 32 bits se usa **"MSYS2 MINGW32"** y en el paso siguiente se cambia `x86_64` por `i686`.

### 2.2 Instalar el compilador, make y SDL2
En la terminal MINGW64:

```bash
pacman -Syu          # si la terminal se cierra, volver a abrirla y repetir
pacman -S --needed make mingw-w64-x86_64-gcc mingw-w64-x86_64-SDL2
```

### 2.3 Compilar
Ir a la carpeta del proyecto. Las unidades de Windows aparecen como `/c`, `/d`, etc. Por ejemplo, si está en `D:\RECOMPILACION\15x15-codigo`:

```bash
cd /d/RECOMPILACION/15x15-codigo
make
```

### 2.4 Ejecutar
Se genera **`15x15.exe`** con icono. SDL2 queda enlazado de forma estática, así que
**no necesita `SDL2.dll`** y se puede copiar a cualquier PC con Windows 7 a 11. Para abrirlo, doble clic o:

```bash
./15x15.exe
```

---

## 3. Qué hace `make` paso a paso

```
tools/bin2c.c ──gcc──► build/bin2c          (herramienta auxiliar)
data/*.dat ──bin2c──► build/assets_data.c   (datos originales como arreglos C)
res/15x15.rc ──windres──► build/icono.o     (solo Windows: icono)
src/*.c + assets_data.c ──gcc + SDL2──► 15x15 / 15x15.exe
```

Comandos útiles:

| Comando | Acción |
|---|---|
| `make` | compila |
| `make run` | compila y ejecuta |
| `make clean` | borra `build/` y el ejecutable |

---

## 4. Opciones del ejecutable

```
15x15 --fullscreen     pantalla completa (también F11 o Alt+Enter dentro del juego)
15x15 --scale=4        ventana más grande (por defecto 3 = 960x720)
15x15 --nosound        sin sonido
```

---

## 5. Cómo se juega

1. Elegir dimensión **3 x 3** o **4 x 4** (flechas + Enter, o clic).
2. En la pantalla principal:
   * **Selector superior**: volumen 1–3 (los libros del estante).
   * **Selector inferior**: 00 = portada, 01–05 = rompecabezas.
   * **Botón 1**: barajar y empezar. **Botón 2**: TOP TEN. **Botón 3**: créditos.
   * **Flecha**: volver a elegir dimensión. **Altavoz**: sonido on/off. **STOP**: salir.
3. Clic en una ficha junto al hueco para moverla (o con las flechas del teclado).
4. La puntuación empieza en 499 (3x3) o 999 (4x4) y baja 1 por movimiento y 1 por segundo.
   Si no haces nada ~13 s, el sabio sale, mueve una ficha y se queda en el hueco.
5. **F9** (modo demostración): deja el rompecabezas a un movimiento de resolverse.

---

## 6. Estructura del código

| Archivo | Contenido |
|---|---|
| `src/game.c` | programa principal: ventana, pantallas, lógica del rompecabezas, récords |
| `src/nlarc.c/.h` | lector de los contenedores "NL": descifrado del directorio y descompresión LZSS |
| `src/gfx.c/.h` | emulación del modo VGA 13h (320x200, 256 colores), imágenes NGB, fuentes NGF, paletas |
| `src/snd.c/.h` | mezclador de efectos de sonido .SND (PCM 8 bits) |
| `tools/bin2c.c` | convierte los archivos de datos en código C para incrustarlos |
| `data/` | archivos originales del juego de 1996 |
| `res/` | icono y recurso de versión para Windows |

### Formatos del juego original (obtenidos por ingeniería inversa de `PUZZLE.EXE`)

* **Contenedor NL**: firma `"NL"`, número de entradas y un directorio de 26 bytes por entrada,
  **cifrado** con una clave móvil (función `nl_decrypt`, equivalente a la rutina en `0x0A9A3` del ejecutable).
* **Compresión**: LZSS de Okumura (ventana de 4096 bytes) con los bytes de entrada negados
  (función `lzss_decode`, rutina `0x0B926`).
* **NGB**: imagen RLE con cabecera de 16 bytes y firma `AB CD EF 01`.
* **NGF**: fuente de mapa de bits. **PAL**: paleta VGA de 6 bits. **SND**: PCM de 8 bits con signo.

---

## 7. Problemas frecuentes

| Problema | Solución |
|---|---|
| `SDL.h: No such file or directory` | Falta SDL2: en Linux instalar `libsdl2-dev`; en MSYS2, `mingw-w64-x86_64-SDL2`. |
| `sdl2-config: command not found` | Igual que arriba. En Windows, asegurarse de usar la terminal **MINGW64** y no "MSYS". |
| `make: command not found` (Windows) | `pacman -S make` en la terminal MINGW64. |
| En Windows pide `SDL2.dll` | Se compiló sin el modo estático. Copiar `C:\msys64\mingw64\bin\SDL2.dll` junto al `.exe`. |
| No hay sonido en Linux | Revisar que PulseAudio/PipeWire esté activo; probar con `--nosound` para descartar. |
| Ventana muy chica o muy grande | Usar `--scale=N` o F11 para pantalla completa. |

---

Juego original © 1996 NIKITA Ltd. & IFTECH Software AB.
Port con fines académicos: Daniela Dorantes Callejas, Ingeniería en Sistemas Computacionales, TecNM – ITSJR.
