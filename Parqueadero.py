tarifa = 2000 # x hora
hora = 0
multa_fija = 5000
menu = "\n0 a 5 horas: $2000 x hora \n5 horas: $2000 x hora + multa fija de $5000"

while True:
    print("\n*********************")
    print("Bienvenido a Rapicard")
    print("********************* \n")

    print(f"Este es nuestro menu: {menu}")
    print("------------------------------------------------------------")

    while True:
        try:
            guardado = int(input("Hola vas a dejar el vehiculo o vas a reclamarlo? \n 1. Dejar vehiculo \n 2. Reclamar vehiculo\n 3. salir del programa \n Tu respuesta es: "))
            break
        except ValueError:
            print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

    if(guardado == 1):
        placa = input("Dime la placa del vehiculo: ")
        marca = input("Cual es la marca del vehiculo? ")
        nombre = input("Cual es el nombre del propietario del veihculo: ")
        print("\n*********************************************")
        print("Su vehiculo a sido guardado exitosa mente..")
        print("*********************************************")
    elif(guardado == 2):

        while True:
            try:
                pregunta = int(input("Cuantas horas dejaste el carro? "))
                break
            except ValueError:
                print("No tienes un carro agregado. \n Deja primero el vehiculo...")

        total = hora + pregunta * tarifa
        total_multa = total + multa_fija
        credenciales = f"Tu placa es: {placa} \n Tu marca es: {marca} \n El nombre responsable es: {nombre}"

        if(pregunta >=1 and pregunta <=5):
            print(f"lo dejaste {pregunta} horas \n El costro total es: {total}")
            print(f"Y tus credenciales del vehiculo son: {credenciales}")
        elif(pregunta >5):
            print(f"Te pasaste de las 5 horas y lo dejaste: {pregunta} \n Se te dara la multa fija \n El costo total es: {total_multa}")
    elif(guardado == 3):
        print("Hasta luego...")
        break
    else:
        print("El numero seleccionado no exite intentalo otra vez..")
