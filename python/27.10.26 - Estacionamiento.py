## Reto 1
## Estacionamiento
## 27.10.26

tarifa_hora = 0
tolerancia = 15
tope_diario = 150

tarifa = 0

hora_entrada = 0
hora_salida = 0
minuto_entrada = 0
minuto_salida = 0

minutos = 0

def boletoPerdido():
    tarifa = 200

def boletoNoPerdido():
    hora_entrada = int(input("Ingrese su hora de entrada"))
    minuto_entrada = int(input("Ingrese su minuto de entrada"))
    hora_salida = int(input("Ingrese su hora de salida"))
    minuto_salida = int(input("Ingrese su minuto de salida"))

    entrada = hora_entrada * 60 + minuto_entrada
    salida = hora_salida * 60 + minuto_salida
    minutos = salida - entrada

    if minutos < 0:
        print("Error: La hora de salida es anterior a la de entrada")
    else:
        print("Tiempo de estancia: ", minutos // 60, "h", minutos % 60,"min")

        if minutos <= tolerancia:
            print("Dentro de la tolerancia: No pagas nada.")
        else:
            horas = minutos // 60
            if minutos % 60 != 0:
                horas = horas + 1

            total = horas * tarifa_hora
            if total > tope_diario:
                print("Se aplica el tope diario")
                total = tope_diario

            print("Horas cobradas:", horas)
            print("Total a pagar: $", total)

x = True
while x: 
    print("¿Perdio su boleto?")
    answer = input("[1] Si [2] No [3] Salir")
    match (answer):
        case 1:
            boletoPerdido()
        case 2:
            boletoNoPerdido()
        case 3:
            x = False
        case _:
            print("Respuesta invalida")

