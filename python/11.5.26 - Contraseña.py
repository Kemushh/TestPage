def main():
    usuario_registrado = "ana.lopez"
    password_registrada = "Tabasco2026"
    
    usuario = input("------------ Portal Escolar ------------\n\nIngrese su usuario\n\n").strip().lower()
    
    if usuario != usuario_registrado:
        print("\nUsuario no encontrado\n")
    else:
        actual = input("\nIngrese su contraseña actual\n\n")
        if actual != password_registrada:
            print("\nContraseña incorrecta\n")
        else:
            nueva = input("\nIngrese la nueva contraseña:\n\n")
            confirmacion = input("\nConfirme la nueva contraseña:\n\n")
            
            if len(nueva) < 8:
                print(f"\nRechazada, tiene menos de 8 caracteres (tiene {len(nueva)})")
            elif nueva == password_registrada:
                print("\nRechazada, la nueva contraseña es igual a la actual")
            elif nueva.lower() == usuario_registrado:
                print("\nRechazada, la contraseña es igual al nombre de usuario")
            elif nueva.lower() == password_registrada.lower():
                print("\nRechazada, solo cambió mayúsculas o minúsculas de la actual")
            elif nueva != confirmacion:
                print("\nRechazada, la confirmación no coincide")
            else:
                print("\nContraseña actualizada")

main()