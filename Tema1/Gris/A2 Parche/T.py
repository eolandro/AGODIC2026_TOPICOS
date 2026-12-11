from pathlib import Path as path

RutaOriginal = path('hackame0.exe')
RutaParche = path('hackame0_parche.exe')
Desplazamiento = 0x212

if RutaOriginal.exists():
	with RutaOriginal.open("rb") as original:
		Buffer0 = original.read(0x212)
		Buffer0 = Buffer0 + b'\x00'  
		original.read(1) 
		Buffer1 = original.read()
		with RutaParche.open("wb") as parche:
			parche.write(Buffer0)
			parche.write(Buffer1)

else:
	print('NO SE ENCONTRO:', RutaOriginal.resolve())