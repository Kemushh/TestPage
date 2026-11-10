def calcular_edad():
    nacimiento_year = int(input("Proporciona el año de nacimiento: "))
    actually_year = int(input("Proporcionar año actual: "))
    
    edad = actually_year - nacimiento_year
    print(f"Tu edad es de: {edad}")
    

calcular_edad()
