print("*****************************************")
print("Beinvenido a tecno plus..")
print("*****************************************")

prueba_tecnica = 0.70 
preuba_logica = 0.30 

while True:

    while True:
        try:
            nota1 = float(input("Ingresa tu primera nota. de 0.0 a 5.0 \n Tu nota es: "))
            break
        except ValueError:
            print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

    if(nota1 < 0):
        print("No se permiten numero por de bajo de 0.0")

    while True:
        try:
            nota2 = float(input("Ingresa tu segunda nota. de 0.0 a 5.0 \n Tu nota es: "))
            break
        except ValueError:
            print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

    if(nota2 < 0):
        print("No se permiten numero por de bajo de 0.0 \n Volvamos a poner las notas")

    calculo = nota1 * prueba_tecnica + preuba_logica * nota2
    nota_final = calculo 
    
    if(nota1 and nota2 >= 0):
        
        if(nota_final >= 3):
            print(f"Felicidades tu nota es: {nota_final} Aprobaste..")
        elif(nota_final >=2 and nota_final <3):
            print(f"Tu nota es: {nota_final} Revision..")
        else:
            print(f"Tu nota es: {nota_final} reprobado...")

    while True:
        try:
            salr = int(input("Quieres seguir poniendo notas? \n 1. Si \n 2. No \nTu respuesta es: "))
            break
        except ValueError:
            print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

    if(salr == 2):
        print("Cerrando pedido....")
        break
    elif(salr == 1):
        print("Siguiendo con las......")
        
