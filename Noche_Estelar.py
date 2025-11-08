while True:
    edad = int(input("Cuantos años tienes? "))

    if(edad >= 18):
        print(f"Tu edad es: {edad}")

        while True:
            try:
                pregunta = int( input("Tienes documento? \n 1. Si \n 2. No \n Tu respuesta es: "))
                break
            except ValueError:
                print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

        if(pregunta == 2):
            print(f"Lo siento tu edad es: {edad} \n Pero necesitamos tu documento Por lo tanto estas denegado...")
        elif(pregunta == 1):

            while True:
                try:
                    documento = int(input("Cual es tu documento? "))
                    break
                except ValueError:
                    print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

            print("Puedes entrar, Que disfrutes....")  

    elif(edad < 18):
        print("no puedes ingresar por tu edad...")
    
        while True:
            try:
                info = int(input("Seguimos anotando gente para la fiesta?.. \n 1. Si \n 1. No \n Tu respuesta es: "))
                break
            except ValueError:
                    print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

    if(info == 2):
        print("Cerrando programa fiestero.....")
        break
    elif(info == 1):
        print("Sigamos con la fiesta...")

