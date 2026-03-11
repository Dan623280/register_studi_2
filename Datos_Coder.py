from Dicionario import Datos
from funciones import modulo
def datos_coder():
    Numero_de_modulos = 3
    try:
        nombre = input("Colocar nombre: ")
        print("")
        print("Datos Registrados de ", nombre)
        for i in range(1,Numero_de_modulos+1):
            var_modulo = modulo(i)
            print("")
            print(var_modulo)
            print("Desarrollo: ",Datos[var_modulo][nombre]["Desarrollo"])
            print("Habilidades: ",Datos[var_modulo][nombre]["Habilidades"])
            print("Ingles: ",Datos[var_modulo][nombre]["Ingles"])
            print("Promedio: ",Datos[var_modulo][nombre]["Promedio"])
            print("Estado: ",Datos[var_modulo][nombre]["Estado"])
            print("")
        return False

    except:
        print("nombre no valido")