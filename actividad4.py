"""
Esta es la actividad 4 con  el uso del si el sino y un menu de opciones
trabajo realizado con fecha de 6 de agosto 
trabajo realizdo por Mary Ojeda
"""
print("""
         MENU DE OPCIONES
      1. Positivo o  negativo o cero
      2. Par o impar
      3. Evaluacion de notas
      4. Clasificacion por edad
      5. Tarifas de transporte
""")
opc = int(input("Seleccione una opcion: "))
if opc == 1:
    print ("Determina si es Positivo o  negativo o cero ")
    num = int(input("Digite el numero: "))
    if num > 0: 
        print (f"{num} Es positivo ") 
    elif num < 0:   
        print (f"{num} Es negativo ") 
    else:
         print (f"{num} Es cero")
elif opc == 2:
    print ("Determina si es par o impar ")
    num = int(input("Digite el numero: "))
    if num % 2 == 0: 
        print (f"{num} Es par ") 
    else:
         print (f"{num} Es impar")
elif opc == 3:
    print ("Evaluacion de notas")
    nota = float(input("Digite la nota entre 0 y 5: "))
    if nota < 3:  
        print (f"{nota} Es reprobado ") 
    elif nota < 4.5:   
        print (f"{nota} Es aprobado ") 
    elif nota <= 5:   
        print (f"{nota} Es excelente ") 
    else:
         print (f"{nota} Esta errado")
elif opc == 4:
    print ("Clasificacion por edad")
    edad = int (input("Digite la edad: "))
    if edad < 12:  
        print (f"{edad} Es niño ") 
    elif edad <= 17:   
        print (f"{edad} Es adolecente") 
    elif edad <= 59:   
        print (f"{edad} Es adulto ") 
    else:
         print (f"{edad} Es adulto mayor")
elif opc == 5:
    print ("Tarifa de trasporte")
    edad = int (input(" Digite la edad: "))
    if edad < 5:  
        print (f"{edad} Pasaje gratis") 
    elif edad <= 12:   
        print (f"{edad} Paga tarifa infantil $2000") 
    elif edad <= 59:   
        print (f"{edad} Paga tarifa plena $3500 ") 
    else:
         print (f"{edad} Paga tarifa reducida $2500")
else:
    print("adios")