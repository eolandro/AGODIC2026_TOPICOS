from pathlib import Path

base = Path(__file__).resolve().parent
origen = base / "T.exe"
destino = base / "T_parchado.exe"

posicion = 0x248
secuencia_parche = [0x74, 0x17, 0x90, 0x90, 0x90, 0x90]

if origen.is_file():
    contenido = bytearray(origen.read_bytes())

    for indice, valor in enumerate(secuencia_parche):
        contenido[posicion + indice] = valor

    destino.write_bytes(contenido)
    print(f"Archivo creado con éxito en: {destino}")
else:
    print("No se encontró el archivo T.exe en el directorio.")