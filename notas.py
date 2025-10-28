num = 0
lista = []
while num < 3:
    nombre = input("Entre el nombre de alumno: ")
    notas = int(input("Entre el nota de alumno: "))
    lista.append((nombre, notas))
    num += 1
print(lista)