from registrar_notas import registrar_notas
from registrar_coders import registrar_estudiante
from Datos_Coder import datos_coder
while True:
    print("Menu")
    print("1. Registrar coders")
    print("2. Ver Datos por Coder")
    print("3. Registrar Notas")
    try:
        numero = int(input("Colocar Numero: "))
    
        if numero == 1:
            while True:
                Var_registrar_coders = registrar_estudiante
                print(Var_registrar_coders)
                if Var_registrar_coders == False:
                    break
        elif numero == 2:
            while True:
                Var_Datos_coder = datos_coder()
                print(Var_Datos_coder)
                if Var_Datos_coder == False:
                    break
                    
        elif numero == 3:
            while True:
                Var_registrar_notas = registrar_notas()
                if Var_registrar_notas:
                    print(Var_registrar_notas)
                else:
                    break
        else:
            print("Valor no valido")
    except:
        print("valor no valido")
