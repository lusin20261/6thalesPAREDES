print("================")
print("BIENVENIDO")
print("================")
while True:
    print("")
    print("¿Que operación deseas realizar?")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Raíz cuadrada")
    print("7. Salir")
    print("----------------")
    opcion = input("Elige una opción: ")
    if opcion == "1":
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))
        print("El resultado es:", num1 + num2)
    elif opcion == "2":
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))
        print("El resultado es:", num1 - num2)
    elif opcion == "3":
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))
        print("El resultado es:", num1 * num2)
    elif opcion == "4":
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))
        if num2 == 0:
            print("Error: no se puede dividir entre 0.")
        else:
            print("El resultado es:", num1 / num2)
    elif opcion == "5":
        num1 = float(input("Ingresa la base: "))
        num2 = float(input("Ingresa el exponente: "))
        print("El resultado es:", num1 ** num2)
    elif opcion == "6":
        num1 = float(input("Ingresa el número: "))
        if num1 < 0:
            print("Error: no se puede sacar raíz de un número negativo.")
        else:
            print("El resultado es:", num1 ** 0.5)
    elif opcion == "7":
        print("¡Hasta luego!")
        break
    else:
        print("Opción inválida.")   