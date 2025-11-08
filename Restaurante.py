menu = 12000
bebida_si = 3000
iva = 0.08  

print("********************************")
print("Bienvenido a El sabor colombiano")
print("********************************")

while True:

    print(f"Nuestro menú es: \n 1. El menú cuesta: {menu} \n 2. Las bebidas cuestan: {bebida_si}")

    while True:
        try:
            comida = int(input("¿Quieres que te demos el menú? \n 1. Sí \n 2. No \nTu respuesta es: "))
            break
        except ValueError:
            print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")
    
    while True:
        try:
            bebida = int(input("¿Quieres que te demos la bebida? \n 1. Sí \n 2. No \nTu respuesta es: "))
            break
        except ValueError:
            print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

    total = 0

    if comida == 1:
        print(f"Se te agregó a la cuenta el menú del día de: {menu}")
        total += menu
    else:
        print("No se te agregará a la cuenta el menú del día.")

    if bebida == 1:
        print(f"Se te agregó a la cuenta la bebida de: {bebida_si}")
        total += bebida_si
    else:
        print("No se te agregará a la cuenta el costo de la bebida.")

    total_iva = total * iva
    total_con_iva = total + total_iva

    print("********************************")
    print(f"Tu cuenta sin IVA es: {total}")
    print(f"IVA (8%): {total_iva}")
    print(f"Total a pagar con IVA: {total_con_iva}")
    print("********************************")

    while True:
        try:
            mensaje = int(input("Quieres seguir pidiendo o no? \n 1. Si \n 2. No \nTu respuesta es: "))
            break
        except ValueError:
            print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

    if(mensaje == 2):
        print("Cerrando pedido....")
        break
    else:
        print("Seguir con el pedido....")
