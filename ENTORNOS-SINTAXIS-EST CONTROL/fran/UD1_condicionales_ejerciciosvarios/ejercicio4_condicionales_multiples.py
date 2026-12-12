# Declaramos las variables
nombre = input("Nombre del alumno: ")
nota_media = float(input("Nota media del curso: "))
renta = float(input("Renta familiar anual: "))
asistencia = int(input("Porcentaje de asistencia: "))
familia_numerosa = input("¿Es familia numerosa? (s/n)")

#Comprobamos la beca que obtendría el alumno
if nota_media >= 9 and asistencia >= 90 and renta < 30000:
    beca = "Beca de excelencia"
elif nota_media >= 6.5 and asistencia >=80 and (renta < 20000 or familia_numerosa =="s" or familia_numerosa == "S"):
    beca = "Beca general"
else:
    beca = "No tiene beca"
    
print(f"Alumno: {nombre}")
print(beca)