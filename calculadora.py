print("1. Suma")
print("2. Resta")
print("3. Multiplicación")
print("4. División")
print("5. Número al cuadrado")
print("6. Exponente")

opcion = input ("Elija la operación que quiera realizar:")

if opcion == "5":
    num = float(input("Ingresa el número: "))
    if num >= 0:
        print(f"Resultado: {num ** 0.5}")
    else:
        print("No se puede sacar raíz con un número negativo")

elif opcion == "6":
    base = float(input("Ingresa la base: "))
    exponente = float(input("Ingresa el exponente: "))

    print(f"Resultado: {base ** exponente}")

else: 
    num1 = float(input("Número 1: "))
    num2 = float(input("Número 2: "))

num1 = (input("Ingresa el primer número"))
num2 = (input("Ingresa el segundo número"))
resultado = float(num1) + float(num2)
if opcion == "1":
    print(f"Resultado: {num1 + num2}")
elif opcion == "2":
    print(f"Resultado: {num1 - num2}")
elif opcion == "3":
    print(f"Resultado: {num1 * num2}")
elif opcion == "4":
    if num2 != 0:
        print(f"Resultado: {num1 / num2}")
    else:
        print("No se puede dividir entre 0")




