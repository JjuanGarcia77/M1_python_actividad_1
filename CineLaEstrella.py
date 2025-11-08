while True:

    while True:
        try:
            edad = int(input("Cual es tu edad: "))
            break
        except ValueError:
            print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

    if(edad > 0 and edad < 5):
        print("Tu entrada es gratis..")
    elif(edad >= 5 and edad <= 11):
        print("Tu entrada cuesta $5.000")
    elif(edad >= 12 and edad <=59):
        print("Tu entrada cuesta $8.000")
    elif(edad >= 60):
        print("Tu entrada cuesta $4.000 (Descuento de adulto mayor)")
    else:
        print("La edad que dijitas no existe digitala denuevo")


    while True:
        try:
            mensaje = int(input("Quieres volver a preguntar? \n 1. Si \n 2. No \n Tu respuesta es: "))
            break
        except ValueError:
            print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")
            
    if(mensaje == 2):
        print("Cerrando sesion......")
        break
    elif(mensaje == 1):
        print("Siguiendo con el programa...")