from os import system
from funciones import *
cartelera = {
'P101': [5990, 40],
'P102': [7990, 0],
'P103': [4990, 25],
'P104': [6990, 12],
'P105': [8990, 8],
'P106': [7490, 3],
}
opc=0
while True:
    print("1.-Cupos por genero")
    print("2.-Busqueda de peliculas por tango de precio")
    print("3.-Actualiar precio de pelicula")
    print("4.-Agregar pelicula")
    print("5.-Eliminar pelicula")
    print("6.-Salir")
    opc=int(input("ingrese una opcion"))
    
    match(opc):
        case 1:
            cupos_genero

        case 2:
            busqueda_precio

        case 3:
            buscar_codigo
            actualizar_precio

        case 4:
            agregar_pelicula

        case 5:
            buscar_codigo
            eliminar_pelicula

        case 6:
            break