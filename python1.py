import random

print('Cuantos niños son')
op = 0
cantp = 0
total = 0
while op != 4:
    print('1.- Niño (1-17) 1000')
    print('2.- Adulto (18-63) 3000')
    print('3.- Adulto mayor (64 o mas) 1500')
    print('4.- Salir')

    op = int(input('Seleccione una opcion: '))
    match op:
        case 1:
            cant = int(input('Ingrese cuantos niños son '))
            while cant > 10 or cant < 1:
                cant = int(input('Ingrese cuantos niños son correctamente '))
            cantp += cant
            total += 1000*cant
        case 2:
            cant = int(input('Ingrese cuantos adultos son '))
            while cant > 10 or cant < 1:
                cant = int(input('Ingrese cuantos adultos son correctamente '))
            cantp += cant
            total += 3000*cant
        case 3:
            cant = int(input('Ingrese cuantos adultos mayores son '))
            while cant > 10 or cant < 1:
                cant = int(input('Ingrese cuantos adultos mayores son correctamente '))
            cantp += cant
            total += 1500*cant
        case 4:
            print('Saliendo del programa')
            print(f'El total a pagar es {total}')
            print(f'El total de personas es {cantp}')
            
        case _:
            print('Ingrese una opcion valida')