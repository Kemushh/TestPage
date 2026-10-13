print("---------- CALCULADORA AURA 67 ----------\n[1] Sumar\n[2] Resta\n[3] Multiplicacion\n[4] Division\n");

x = True;
iteraccion = [];
operation = 0;

while x:
    answer = input("Ingrese la operacion que quiera realizar\n");
    match int(answer):
        case 1:
            count = input("Ingrese la cantidad de terminos a sumar\n");
            for i in range(int(count)):
                answer = input(f"Ingrese la cantidad {i+1}\n");
                operation += int(answer);
            x = False;
            
        case 2:
            count = input("Ingrese la cantidad de terminos a restar\n");
            for i in range(int(count)):
                            answer = input(f"Ingrese la cantidad {i+1}\n");
                            operation -= int(answer);
            x = False;

        case 3:
            count = input("Ingrese la cantidad de terminos a multiplicacion\n");
            for i in range(int(count)):
                            answer = input(f"Ingrese la cantidad {i+1}\n");
                            operation *= int(answer);
            x = False;
                                                                        
        case 4:
            count = input("Ingrese la cantidad de terminos a division\n");
            for i in range(int(count)):
                            answer = input(f"Ingrese la cantidad {i+1}\n");
                            operation /= int(answer);
            x = False;
            
        case _:
            print("Opcion invalida");
    print(f"La respuesta fue: {operation}");

