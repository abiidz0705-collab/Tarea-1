class Estudiante:
    """
    La clase Estudiante representa un modelo general de un alumno.
    Define atributos como nombre, carrera, ciclo y nota.
    """

    def __init__(self, nombre, carrera, ciclo, nota=0.0):
        # 1. Definición de Atributos 
        self.nombre = nombre            
        self.carrera = carrera          
        self.ciclo = ciclo             
        self.nota = nota                
    # 2. Implementación de Métodos Funcionales 
    def actualizar_nota(self, nueva_nota):
        self.nota = nueva_nota

    def mostrar_informacion(self):
        print(f"Estudiante: {self.nombre}")
        print(f"Carrera: {self.carrera} ({self.ciclo})")
        print(f"Nota actual: {self.nota} / 10.0")

if __name__ == "__main__":
    print("=== DEMOSTRACIÓN DE POO: ENTIDAD ESTUDIANTE ===\n")

    # 3. Creación y uso del PRIMER OBJETO
    estudiante1 = Estudiante("Carlos Vega", "Tecnologías de la Información", "Primer Ciclo")
    
    # Uso de métodos en el primer objeto
    estudiante1.actualizar_nota(8.5)
    estudiante1.mostrar_informacion()

    print("-" * 40)  # Separador visual en la terminal

    # 4. Creación y uso del SEGUNDO OBJETO
    estudiante2 = Estudiante("Ana Narváez", "Tecnologías de la Información", "Primer Ciclo", 9.2)
    
    # Uso de métodos en el segundo objeto
    estudiante2.mostrar_informacion()
    