from datetime import datetime

def calcular_edad(fecha_nacimiento):
    hoy = datetime.today()
    edad = hoy.year - fecha_nacimiento.year
    if (hoy.month, hoy.day) < (fecha_nacimiento.month, fecha_nacimiento.day):
        edad -= 1
    return edad


print("========= SISTEMA DE TIQUETES LATAM =========")

identificacion = input("Identificación: ")
nombres = input("Nombres: ")
apellidos = input("Apellidos: ")
email = input("Email: ")

while True:
    try:
        fecha_str = input("Fecha de nacimiento (YYYY-MM-DD): ")
        fecha_nacimiento = datetime.strptime(fecha_str, "%Y-%m-%d")
        break
    except:
        print("⚠ Formato incorrecto. Use YYYY-MM-DD")

edad = calcular_edad(fecha_nacimiento)

nacionalidad = input("Nacionalidad (colombiano/extranjero): ").lower()
embarazada = input("¿Está embarazada? (si/no): ").lower()

print("\nSeleccione trayecto:")
print("1. Bogotá - Medellín ($300000)")
print("2. Bogotá - Leticia ($500000)")
print("3. Medellín - Cartagena ($400000)")

opcion = int(input("Opción: "))

if opcion == 1:
    origen = "Bogotá"
    destino = "Medellín"
    precio_base = 300000
    costo_exceso = 15000
elif opcion == 2:
    origen = "Bogotá"
    destino = "Leticia"
    precio_base = 500000
    costo_exceso = 30000
elif opcion == 3:
    origen = "Medellín"
    destino = "Cartagena"
    precio_base = 400000
    costo_exceso = 20000
else:
    print("Trayecto inválido")
    exit()

precio_original = precio_base

if embarazada == "si":
    precio_base = precio_base * 0.10

tarifa_aeroportuaria = precio_base * 0.20

peso = float(input("Peso del equipaje (kg): "))
valor_exceso = 0

if peso > 20:
    exceso = peso - 20
    if edad > 70 or edad < 5:
        valor_exceso = 0
    else:
        valor_exceso = exceso * costo_exceso

total = precio_base + tarifa_aeroportuaria + valor_exceso

print("\n========= RESUMEN DEL TIQUETE =========")
print("Pasajero:", nombres, apellidos)
print("Edad:", edad)
print("Trayecto:", origen, "-", destino)
print("Precio original:", precio_original)
print("Precio aplicado:", precio_base)
print("Tarifa aeroportuaria (20%):", tarifa_aeroportuaria)
print("Exceso equipaje:", valor_exceso)

if nacionalidad == "colombiano":
    print("TOTAL A PAGAR:", total, "COP")
else:
    tasa_usd = 4000
    tasa_eur = 4500
    print("Seleccione moneda: 1. USD  2. EUR")
    moneda = int(input("Opción: "))
    if moneda == 1:
        print("TOTAL A PAGAR:", round(total / tasa_usd, 2), "USD")
    else:
        print("TOTAL A PAGAR:", round(total / tasa_eur, 2), "EUR")
