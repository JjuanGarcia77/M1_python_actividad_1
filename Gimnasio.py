puntos = 0

while True:

    while True:
        try:
            dias = int(input("Cuantos dias entrenaste en la semana? "))
            break
        except ValueError:
            print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")
                
    if(dias >= 4):
        print("¡Exelente diciplina! Ganaste 1 punto de energia")
        puntos += 1
    elif(dias == 2 or dias == 3):
        print("Bien , pero puedes dar mas ")
    elif(dias == 0 or dias == 1):
        print("No aflojes, tu puedes mejorar")

    while True:
        try:
            ver = int(input("Quieres ver tus puntos? \n 1. Si \n 2. No \n Tu respuesta es: "))
            break
        except ValueError:
            print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

    if(ver == 1):
        if puntos > 0:
            print(f"Tus puntos acomulados son: {puntos}")
        elif puntos <= 0:
            print(f"Lo siento tus puntos son: {puntos} entrena y consiguelos..")

    while True:
        try:
            fin = int(input("Quieres seguir o cerrar sesion? \n 1. Si \n 2. No \n Tu respuesta es: "))
            break
        except ValueError:
            print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

    if(fin == 2):
        print("Cerrando sesion...")
        break
    elif(fin == 1):
        print("Siguiendo con la motivacion...")