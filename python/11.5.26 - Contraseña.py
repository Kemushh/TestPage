def cambiar_password():
    usuario_registrado = "ana.lopez"
    password_registrada = "Tabasco2026"
    
    print("------------ Portal Escolar ------------")
    usuario = input("Ingrese su usuario:\n").strip().lower()
    
    if usuario != usuario_registrado:
        print("Usuario no encontrado")
    else:
        actual = input("Ingrese su contraseña actual:\n")
        if actual != password_registrada:
            print("Contraseña incorrecta")
        else:
            nueva = input("Ingrese la nueva contraseña:\n")
            confirmacion = input("Confirme la nueva contraseña:\n")
            
            if len(nueva) < 8:
                print(f"Rechazada: tiene menos de 8 caracteres (tiene {len(nueva)})")
            elif nueva == password_registrada:
                print("Rechazada: la nueva contraseña es igual a la actual")
            elif nueva.lower() == usuario_registrado:
                print("Rechazada: la contraseña es igual al nombre de usuario")
            elif nueva.lower() == password_registrada.lower():
                print("Rechazada: solo cambió mayúsculas o minúsculas respecto a la actual")
            elif nueva != confirmacion:
                print("Rechazada: la confirmación no coincide")
            else:
                print("¡Contraseña actualizada correctamente!")

cambiar_password()