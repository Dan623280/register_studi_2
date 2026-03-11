from Dicionario import Datos

def registrar_estudiante():

    Nombre = input("Ingrese el nombre del estudiante: ")

    # verificar si ya existe en el sistema
    if Nombre in Datos["Modulo_1"]:
        print("El estudiante ya existe")     
        return Falsealse
       

    for modulo in Datos:

        Datos[modulo][Nombre] = {
            "Desarrollo": 0,
            "Habilidades": 0,
            "Ingles": 0,
            "Promedio": 0
        }

    return "Estudiante registrado en todos los modulos"