alumnos = {
    'Ana' : 8.5,
    'Luis' : 7.0,
    'Clara' : 9.2
}
def calcular_media(dictionario):
    return sum(dictionario.values()) / len(dictionario)

print('listado de alumnos/notas')
for nombre, nota in alumnos.items():
    print(f'{nombre}: {nota}')
    
print(f'nota media del groupo {calcular_media(alumnos):.2f}')