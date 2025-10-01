# main.py
# Trabajo con Archivos de Texto
# Autor: Mercy Katherine Amaya

# ============================
# 1. Escritura en archivo
# ============================

# Abrimos el archivo en modo escritura ("w")
with open("my_notes.txt", "w", encoding="utf-8") as file:
    file.write("Primera nota: Hoy aprendí a manejar archivos en Python.\n")
    file.write("Segunda nota: El método 'with open' cierra automáticamente el archivo.\n")
    file.write("Tercera nota: Es importante trabajar con encoding para evitar errores con acentos.\n")

# ============================
# 2. Lectura del archivo
# ============================

# Abrimos el archivo en modo lectura ("r")
with open("my_notes.txt", "r", encoding="utf-8") as file:
    for linea in file:
        print(linea.strip())  # Mostramos cada línea sin saltos de más
