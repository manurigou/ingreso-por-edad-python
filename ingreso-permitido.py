# Paso 1: Solicitar al usuario que ingrese la edad del cliente

edad = int(input("Por favor, ingresa tu edad: "))

# Paso 2: Verificar si la edad ingresada cumple con el requisito para entrar al boliche

permitido = True if edad >= 18 else False # ternario

# Paso 3: Mostrar al usuario si su cliente puede o no ingresar a la discoteca

if permitido:
    print("Podes entrar al boliche")
else:
    print("Lo sentimos mucho, no podes entrar al boliche siendo menor")