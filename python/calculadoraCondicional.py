print("================")
print("BIENVENIDO")
print("================")

# --- Verificación de contraseña ---
while True:
    contrasena = input("Ingresa la contraseña: ")
    if contrasena == "6767":
        print("Acceso concedido.")
        break
    else:
        print("Contraseña incorrecta. Intenta de nuevo.")

# --- Calculadora ---
while True:
    print("")
    print("¿Qué operación deseas realizar?")
    print("1. Sumar")
    print("2. Restar")
    print("3. Salir")
    print("----------------")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        try:
            num1 = float(input("Ingresa el primer número: "))
            num2 = float(input("Ingresa el segundo número: "))
            print("")
            print(f"El resultado de {num1} + {num2} es: {num1 + num2}")
        except ValueError:
            print("Error: ingresa solo números.")

    elif opcion == "2":
        try:
            num1 = float(input("Ingresa el primer número: "))
            num2 = float(input("Ingresa el segundo número: "))
            print("")
            print(f"El resultado de {num1} - {num2} es: {num1 - num2}")
        except ValueError:
            print("Error: ingresa solo números.")

    elif opcion == "3":
        print("")
        print("¡Hasta luego!")
        break

    else:
        print("")
        print("Opción inválida. Intenta de nuevo.")   