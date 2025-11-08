producto = 2000
agregar = 5000

descuento1 = 0.85  
descuento2 = 0.90  

while True:

    while True:
        try:
            pedido = int(input(f"\nCada producto cuesta: {producto:,.0f}\n¿Cuántos productos vas a llevar? "))
            break
        except ValueError:
            print("Solo se pueden poner los numero, No letras\n Repitamos la agregacion...")

    total = producto * pedido

    if(pedido <= 0):
        print("No se permiten numero negativos..")
    elif (pedido == 30):
        total_con_descuento = total * descuento1
        print(f"\nTu costo total es de: {total:,.0f}\nCon el 15% de descuento, pagas: {total_con_descuento:,.0f}")
    elif (pedido == 10):
        total_con_descuento = total * descuento2
        print(f"\nTu costo total es de: {total:,.0f}\nCon el 10% de descuento, pagas: {total_con_descuento:,.0f}")
    else:
        total_con_descuento = total
        print(f"\nTu total es: {total:,.0f}")

    if (total_con_descuento < 50000):
        total_con_descuento += agregar
        print(f"Tu compra no sobrepasa los 50 mil, se agregan {agregar:,.0f}.")
        print(f"Tu tarifa total es: {total_con_descuento:,.0f}")
    else:
        print(f"Tu tarifa total es: {total_con_descuento:,.0f}")

    while True:
        try:
            mensaje = int(input("Quieres seguir pidiendo mas productos o no? \n 1. Si \n 2. No \nTu respuesta es: "))
            break
        except ValueError:
            print("Solo se pueden poner los numero, No letras\n Repitamos la agregacion...")

    if(mensaje == 2):
        print("Cerrando pedido....")
        break
    else:
        print("Seguir con el pedido....")
