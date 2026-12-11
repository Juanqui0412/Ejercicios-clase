#Ejercicio 1: Contar del 1 al 10 y que de solo los números pares

"""
for i in range (1,11):

    if i % 2 == 0:
        print(i)
"""

#Ejercicio 2: Suma acumulada

"""
n = int(input("Escribe un número: "))

suma = 0
for i in range(1, n + 1):
    if i % 2 != 0:
        suma = suma + i

print("La suma de los impares del 1 al", n, "es", suma)
"""

#Ejercicio 3: Tabla de multiplicar

"""
numero = int(input("¿De qué número quieres la tabla de multiplicar? "))

for tabla in range(1, numero + 1):
    print("Tabla del", tabla)
    for i in range(1, 11):
        print(tabla * i)
    print()
"""

#Ejercicio 4: Contador de vocales

"""
frase = input("Escribe una frase: ").lower()

contador = 0
a = 0
e = 0
i = 0
o = 0
u = 0

for letra in frase:
    if letra in "aeiouáéíóú":
        contador = contador + 1
        if letra in "AÁaá":
            a = a + 1
        elif letra in "EÉeé":
            e = e + 1
        elif letra in "IÍií":
            i = i + 1
        elif letra in "OÓoó":
            o = o + 1
        elif letra in "UÚuú":
            u = u + 1

print("La frase tiene", contador, "vocales")

print("Tiene", a, "aes")
print("Tiene", e, "ees")
print("Tiene", i, "íes")
print("Tiene", o, "oes")
print("Tiene", u, "úes")
"""
#Ejercicio 5: Pirámide de asteriscos

