#Referenciar a la clase
from Clases.Persona import Persona
class Profesor(Persona):
    def __int__(self):
        super().__init__()
        self.clave = ""
    def leerDatosProfesor(self):
        self.clave = input("Clave: ")
    def mostrarDatosProfesor(self):
        print(self.clave)