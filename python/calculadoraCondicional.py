def banner():
    print("""
╔══════════════════════════════════════════════╗
║        🧮  CALCULADORA  MATEMÁTICA  🧮      ║
║        ~~~~~~  Bienvenido  ~~~~~~            ║
╚══════════════════════════════════════════════╝""")

def separador():
    print("─" * 45)

def despedida():
    print("""
╔══════════════════════════════════════════════╗
║           🌟 ¡Adiós, cuídate! 🌟            ║
║           ~ Hasta la próxima ~               ║
╚══════════════════════════════════════════════╝""")

banner()

while True:
    print("""
  1. ➕  Sumar
  2. ➖  Restar
  3. ✖️  Multiplicar
  4. ➗  Dividir
  5. 📐  Potencia
  6. 📏  Radicación
  7. 🚪  Salir
""")
    separador()
    opcion = input("  ➤ Elige una opción: ")

    if opcion == "1":
        num1 = int(input("  ✏️ Ingresa el primer número: "))
        num2 = int(input("  ✏️ Ingresa el segundo número: "))
        print(f"\n  📌 Resultado: {num1} + {num2} = {num1 + num2}\n")
    elif opcion == "2":
        num1 = int(input("  ✏️ Ingresa el primer número: "))
        num2 = int(input("  ✏️ Ingresa el segundo número: "))
        print(f"\n  📌 Resultado: {num1} - {num2} = {num1 - num2}\n")
    elif opcion == "3":
        num1 = int(input("  ✏️ Ingresa el primer número: "))
        num2 = int(input("  ✏️ Ingresa el segundo número: "))
        print(f"\n  📌 Resultado: {num1} × {num2} = {num1 * num2}\n")
    elif opcion == "4":
        num1 = int(input("  ✏️ Ingresa el primer número: "))
        num2 = int(input("  ✏️ Ingresa el segundo número: "))
        if num2 != 0:
            print(f"\n  📌 Resultado: {num1} ÷ {num2} = {num1 / num2}\n")
        else:
            print(f"\n  ⚠️  Error: ¡No se puede dividir entre cero!\n")
    elif opcion == "5":
        num1 = int(input("  ✏️ Ingresa el primer número: "))
        num2 = int(input("  ✏️ Ingresa el segundo número: "))
        print(f"\n  📌 Resultado: {num1} ^ {num2} = {num1 ** num2}\n")
    elif opcion == "6":
        num1 = int(input("  ✏️ Ingresa el primer número: "))
        num2 = int(input("  ✏️ Ingresa el segundo número: "))
        if num1 < 0:
            print(f"\n  ⚠️  Error: No se puede calcular raíz de número negativo.\n")
        else:
            print(f"\n  📌 Resultado: √{num2}({num1}) = {num1 ** (1/num2):.4f}\n")
    elif opcion == "7":
        despedida()
        break
    else:
        print(f"\n  ❌ Opción incorrecta, intenta de nuevo.\n")   