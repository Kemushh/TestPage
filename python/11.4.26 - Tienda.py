import math

def calcular_envio():
    print("")
    subtotal = float(input("------------ Tienda en Línea ------------\n\nIngrese el subtotal de la compra\n\n"))
    peso_real = float(input("\nIngrese el peso real del paquete (en kg)\n\n"))
    largo = float(input("\nIngrese el largo de la caja \n\n"))
    ancho = float(input("\nIngrese el ancho de la caja \n\n"))
    alto = float(input("\nIngrese el alto de la caja \n\n"))
    
    peso_volumetrico = (largo * ancho * alto) / 5000
    
    if peso_volumetrico > peso_real:
        peso_cobrado = peso_volumetrico
        tipo_cobro = f"Por volumen ({peso_volumetrico:.1f} kg)"
    else:
        peso_cobrado = peso_real
        tipo_cobro = "Por peso real"
        
    if peso_cobrado <= 1:
        costo_envio = 120
    else:
        kg_extra = math.ceil(peso_cobrado - 1)
        costo_envio = 120 + (kg_extra * 35)
        
    print("\n--- Resultados ---\n")
    if subtotal >= 999:
        print(f"Envío gratis. Se ahorró ${costo_envio}")
    else:
        falta = 999 - subtotal
        if peso_cobrado <= 1:
            print(f"Solo tarifa base: ${costo_envio}")
        else:
            print(f"{tipo_cobro}: envío ${costo_envio}")
            
        if falta < costo_envio:
            print(f"Te faltan ${falta:.2f} para el envío gratis; conviene agregar productos.")
        else:
            print(f"Te faltan ${falta:.2f} para el envío gratis; conviene pagar el envío.")

calcular_envio()