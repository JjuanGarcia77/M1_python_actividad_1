chocolate = 4000
vainilla = 3500
opcional = 1000

menu = (
    f"1. Chocolate → ${chocolate}\n"
    f"2. Vainilla → ${vainilla}\n"
    f"Opcional: Topping → ${opcional}"
)

while True:
    print(" Bienvenido a la heladería ")
    print(f"Tenemos estos sabores:\n {menu}")

    mensaje = input("\nEscribe qué sabor de helado quieres: ").lower()

    if (mensaje == "chocolate"):

        while True:
            try:
                desicion = int(input("¿Quieres agregarle un Topping?\n1. Sí\n2. No\nTu respuesta: "))
                break
            except ValueError:
                print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

        if (desicion == 1):
            print(f"Perfecto , tu cuenta total es: ${chocolate + opcional}")
        else:
            print(f"Tu cuenta total es: ${chocolate}")

    elif (mensaje == "vainilla"):

        while True:
            try:
                desicion = int(input("¿Quieres agregarle un Topping?\n1. Sí\n2. No\nTu respuesta: "))
                break
            except ValueError:
                print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

        if desicion == 1:
            print(f"Perfecto , tu cuenta total es: ${vainilla + opcional}")
        else:
            print(f"Tu cuenta total es: ${vainilla}")

    else:
        print("Sabor de helado no disponible. Inténtalo de nuevo...")

    while True:
            try:
                pregunta = int(input("\n¿Quieres pedir otro helado?\n1. Sí\n2. No\nTu respuesta: "))
                break
            except ValueError:
                print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

    if pregunta == 2:
        print("Gracias por pedir en nuestra heladería. ¡Vuelve pronto!")
        break
    elif pregunta == 1:
        print("\n¡Genial! Vamos con otro pedido...\n")