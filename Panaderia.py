print("**************************************")
print("Bienvenido a la panadería de Don Pacho")
print("**************************************")

precio_pan = 300

while True:
    
    while True:
        try:
            ventas = int(input("¿Cuántos panes quieres? "))
            break
        except ValueError:
            print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

    total = precio_pan * ventas

    if (ventas > 50):
        total_con_descuento = total * 0.80  # 20% de descuento
        print(f"Felicidades, tienes el 20% de descuento \nTotal a pagar: ${total_con_descuento}")
    elif (ventas > 20):
        total_con_descuento = total * 0.90  # 10% de descuento
        print(f"Felicidades, tienes el 10% de descuento \nTotal a pagar: ${total_con_descuento}")
    elif(ventas > 0 or ventas <= 20):
        print(f"Total a pagar: ${total}")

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
