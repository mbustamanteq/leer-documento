import sys
import string
 
 
def leer_texto(ruta_archivo):
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            return archivo.read()
    except FileNotFoundError:
        print(f"Error: no se encontro el archivo '{ruta_archivo}'.")
        sys.exit(1)
 
 
def separar_en_palabras(texto):
    signos_extra = "¿¡“”‘’—-"
    tabla_traduccion = str.maketrans("", "", string.punctuation + signos_extra)
    texto_limpio = texto.translate(tabla_traduccion)
 
    palabras = texto_limpio.lower().split()
    return palabras
 
 
def calcular_total_palabras(palabras):
    return len(palabras)
 
 
def calcular_palabras_distintas(palabras):
    conjunto_palabras = set(palabras)
    return conjunto_palabras, len(conjunto_palabras)
 
 
def calcular_frecuencias(palabras):
    frecuencias = {}
    for palabra in palabras:
        if palabra in frecuencias:
            frecuencias[palabra] += 1
        else:
            frecuencias[palabra] = 1
    return frecuencias
 
 
def mostrar_tabla_frecuencias(frecuencias):
    print("\n" + "=" * 40)
    print(f"{'PALABRA':<25}{'FRECUENCIA':>15}")
    print("=" * 40)
    for palabra, frecuencia in frecuencias.items():
        print(f"{palabra:<25}{frecuencia:>15}")
    print("=" * 40)
 
 
def palabra_mas_frecuente(frecuencias):
    palabra = max(frecuencias, key=frecuencias.get)
    return palabra, frecuencias[palabra]
 
 
def palabra_menos_frecuente(frecuencias):
    palabra = min(frecuencias, key=frecuencias.get)
    return palabra, frecuencias[palabra]
 
 
def mostrar_orden_alfabetico(frecuencias):
    print("\n" + "=" * 40)
    print("PALABRAS ORDENADAS ALFABETICAMENTE")
    print("=" * 40)
    for palabra in sorted(frecuencias.keys()):
        print(f"{palabra:<25}{frecuencias[palabra]:>15}")
    print("=" * 40)
 
 
def obtener_frecuencia(palabra, frecuencias):
    return frecuencias.get(palabra.lower(), 0)
 
 
def existe_palabra(palabra, frecuencias):
    return palabra.lower() in frecuencias
 
 
def mostrar_resumen_final(total, distintas, mas_frec, menos_frec):
    print("\n" + "=" * 40)
    print("RESUMEN FINAL DEL ANALISIS")
    print("=" * 40)
    print(f"Total de palabras (con repetidas):   {total}")
    print(f"Cantidad de palabras distintas:      {distintas}")
    print(f"Palabra mas frecuente:               '{mas_frec[0]}' ({mas_frec[1]} veces)")
    print(f"Palabra menos frecuente:              '{menos_frec[0]}' ({menos_frec[1]} veces)")
    print("=" * 40)
    