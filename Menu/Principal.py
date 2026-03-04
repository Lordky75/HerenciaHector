from Clases.Alumnos import Alumno
from Clases.Profesores import Profesor
def menuPrincipal():
    while True:
        print("***Menu***")
        print("1. Herencia simple")
        print("2. Herencia multiple")
        print("3. Salir")
        op = int(input("Ingrese la opcion deseada: "))
        match(op):
            case 1:
                alumno = Alumno()
                alumno.leerDatosPersona()
                alumno.leerDatosAlumno()
                alumno.mostrarDatosAlumno()
                alumno.mostrarDatosPersona()
                
                prof = Profesor()
                prof.leerDatosProfesor()
                prof.mostrarDatosProfesor()
            case 2:
                pass
            case 3:
                print("Hasta luego")
                break
            case _:
                print("Dato invalido")