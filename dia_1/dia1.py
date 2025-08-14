## ejercicio basico , crear un print que muestre nombre y ciudad 

nombre = "Romario" 
cuidad = "santa marta"

print("Hola soy ",{nombre} , "y vivo en ",{cuidad})

## Crear variables con diferentes tipos de datos 

nombre = str("Romario")
edad = int(25)
altura = float(1.75)
edad_mayor = bool(True)

print("Mi nombre es:", nombre)
print("Mi edad es:", edad)
print("Mi altura es:", altura)
print("Soy mayor de edad:", edad_mayor)


## Ejercicios de crear input que pidan datos
nombre = input("Ingrese su nombre: ")
edad = int(input("Ingrese su edad: "))
altura = float(input("Ingrese su altura: "))
edad_mayor = bool(input("¿Es mayor de edad? (edad>=18):"))

print("Mi nombre es:", nombre)
print("Mi edad es:", edad)
print("Mi altura es:", altura)
print("Soy mayor de edad:", edad_mayor)

## mini proyecto Calculadora de ahorro simple

saldo_inicial = int(input("Ingrese su saldo: "))
deposito = int(input("Ingrese el monto a depositar: "))
retiro = int(input("Ingrese el monto a retirar: "))

saldo_final = (saldo_inicial + deposito) - retiro
print("Su saldo final es:", saldo_final) 