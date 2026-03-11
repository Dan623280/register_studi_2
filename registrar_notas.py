
from funciones import verificacion, Funcion_calculo, modulo
def registrar_notas():
    print("1. Modulo_1")
    print("2. Modulo_2")
    print("3. Modulo_3")
    print("4. Salir")
    try:
        numero = int(input("Coloque el numero del modulo: "))
        if numero == 1 or numero == 2 or numero == 3:
            var_modulo = modulo(numero)
            nombre_verifi = True
            while nombre_verifi:
                Nombre = verificacion(var_modulo)
                if Nombre:
                    Var_Funcion_Calculo = Funcion_calculo(var_modulo, Nombre)
                    Var_auten_f_calculo = True
                    while Var_auten_f_calculo:
                        if Var_Funcion_Calculo:
                            mensaje=Var_Funcion_Calculo
                            return mensaje
                            Var_auten_f_calculo = False
                            nombre_verifi = False
                        else:
                            mensaje="error"
                            return mensaje
                            Var_auten_f_calculo = False
                else:
                    mensaje="usuario incorrecto"
                    return mensaje
                    nombre_verifi = False
        elif numero == 4:
            return False 
        else:
            mensaje="modulo no existe"
            return mensaje
    except ValueError:
        mensaje="Numero no valido"
        return mensaje

