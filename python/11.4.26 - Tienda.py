import math

def calcular_envio():
    print("")
    subtotal = float(input("------------ Tienda en Línea ------------\n\nIngrese el subtotal de la compra"))
    peso_real = float(input("Ingrese el peso real del paquete (en kg): "))
    largo = float(input("Ingrese el largo de la caja (en cm): "))
    ancho = float(input("Ingrese el ancho de la caja (en cm): "))
    alto = float(input("Ingrese el alto de la caja (en cm): "))
    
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
        
    print("\n--- Resultados ---")
    if subtotal >= 999:
        print(f"Envío gratis; se ahorró ${costo_envio}")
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