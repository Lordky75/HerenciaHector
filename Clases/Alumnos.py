#Referenciar a la clase
from Clases.Persona import Persona
class Alumno(Persona):
    def __int__(self):
        super().__init__()
        self.cuenta = ""
    def leerDatosAlumno(self):
        self.cuenta = input("Cuenta: ")
    def mostrarDatosAlumno(self):
        print(self.cuenta)