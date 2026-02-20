def validar_hora():
    while True:
        try:
            hora = int(input("Ingrese la hora (1-12): "))
            if 1 <= hora <= 12:
                return hora
            else:
                print("Hora inválida, intente nuevamente.")
        except:
            print("Debe ingresar un número.")

def validar_minuto():
    while True:
        try:
            minuto = int(input("Ingrese los minutos (0-59): "))
            if 0 <= minuto <= 59:
                return minuto
            else:
                print("Minutos inválidos, intente nuevamente.")
        except:
            print("Debe ingresar un número.")

def validar_segundo():
    while True:
        try:
            segundo = int(input("Ingrese los segundos (0-59): "))
            if 0 <= segundo <= 59:
                return segundo
            else:
                print("Segundos inválidos, intente nuevamente.")
        except:
            print("Debe ingresar un número.")


print("========================================")
print("      CALCULADORA DE ÁNGULOS DEL RELOJ")
print("========================================")
print("1. Horario – Minutero")
print("2. Minutero – Segundero")
print("3. Horario – Segundero")
print("========================================")

opcion = int(input("Seleccione una opción: "))


if opcion == 1:

    hora = validar_hora()
    minutos = validar_minuto()

    if hora == 12:
        hora = 0

    grados_hora = hora * 30
    grados_minuto = minutos * 6


    diferencia = (grados_minuto - grados_hora) % 360

    print("Desplazamiento horario:", diferencia, "grados")

elif opcion == 2:

    minutos = validar_minuto()
    segundos = validar_segundo()

    grados_minuto = minutos * 6
    grados_segundo = segundos * 6

    diferencia = (grados_segundo - grados_minuto) % 360

    print("Desplazamiento horario:", diferencia, "grados")


elif opcion == 3:

    hora = validar_hora()
    segundos = validar_segundo()

    if hora == 12:
        hora = 0

    grados_hora = hora * 30
    grados_segundo = segundos * 6

    diferencia = (grados_segundo - grados_hora) % 360

    print("Desplazamiento horario:", diferencia, "grados")


else:
    print("Opción inválida.")
