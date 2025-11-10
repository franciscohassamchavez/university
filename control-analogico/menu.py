while True:
    try:
        q = int(input('Ingresar 1 si quieres utilizar el programa normalmente, ingresar 2 para usar el programa del quadrator'))
        if q==1 or q==2:
            if q==1:
                print("Elegiste analizar el programa normal \n")
                import SISO
                break
                
            else:
                print("Elegiste utilizar el programa del cuadrator \n")
                import quad
                break
                
    except ValueError:
        print("Por favor inggresa una opcion valida")