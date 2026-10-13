def calcula_salario():
    dias_laborales = int(input("¿Cuantos dias trabajo en la semana? "))
    horas_extra = int(input("¿Cuantas horas extra trabajo? "))
    
    salario_por_hora = 120
    salario_por_hora_extra = 90
    
    total = (salario_por_hora * (dias_laborales * 8)) + (salario_por_hora_extra * horas_extra)
    print(f"Usted recibio una paga de {total}$")
        

calcula_salario()