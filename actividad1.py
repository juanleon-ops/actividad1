class Estudiante:
    escuela = "Colegio Nacional"   # Variable de clase
    
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera
        self.notas = []
    
    def agregar_nota(self, nota):
        self.notas.append(nota)
    
    def promedio(self):
        if not self.notas:
            return 0
        return sum(self.notas) / len(self.notas)
    
    def info(self):
        return f"Estudiante: {self.nombre} | Carrera: {self.carrera} | Promedio: {self.promedio():.2f}"


# Uso
est = Estudiante("Ana López", 20, "Ingeniería de Sistemas")
est.agregar_nota(85)
est.agregar_nota(92)
est.agregar_nota(78)

print(est.info())