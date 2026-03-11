from Dicionario import Datos

def modulo(numero):
    return f"Modulo_{numero}"



def verificacion(modulo):
    Nombre = input("Coloque el nombre del estudiante: ")

    if Nombre in Datos[modulo].keys():
        return Nombre
    else:
        return 

def Funcion_calculo(modulo, Nombre):

    try:
        Habilidades = int(input("Nota Habilidades Socio emocionales: "))
        Desarrollo = int(input("Nota Habilidades Desarrollo: "))
        Ingles = int(input("Nota Habilidades Ingles: "))
        if (Habilidades >= 0 and Habilidades <= 100) and (Desarrollo >= 0 and Desarrollo <= 100) and (Ingles >= 0 and Ingles <= 100):
            promedio = (Desarrollo * 0.6) + (Habilidades * 0.2) + (Ingles * 0.2)
            Estado = "Sin estado"
            if promedio >= 0 and promedio <= 49:
                Estado = "Reprobado"
            elif promedio >= 50 and promedio < 79:
                Estado = "Regular"
            elif promedio >= 80 and promedio < 100:
                Estado = "Regular"
            else:
                Estado = "error"

            print("Promedio:", promedio)
            print("Estado: ", Estado)

            guardar_promedio = input("Quiere guardar Calculo en el Modulo Y / N: ")

            if guardar_promedio == "Y":
                Datos[modulo][Nombre]["Habilidades"] = Habilidades
                Datos[modulo][Nombre]["Desarrollo"] = Desarrollo
                Datos[modulo][Nombre]["Ingles"] = Ingles
                Datos[modulo][Nombre]["Promedio"] = promedio
                Datos[modulo][Nombre]["Estado"] = Estado
                return "Valores Guardados Correctamente, "

            elif guardar_promedio == "N":
                return "Ok"

            else:
                return "Valor no valido"
        else:
            return "el valor tiene que estar entre 0 y 100"
    except ValueError:
        return "Valor no valido"

    