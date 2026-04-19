# Lista
personas = []

# Set
nombres = set()

while True:
    print("MENU")
    print("1. Agregar persona")
    print("2. Mostrar personas")
    print("3. Salir")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        
        # Validar con set
        if nombre in nombres:
            print("Este nombre ya existe")
            continue
        
        edad = int(input("Edad: "))
        estudiante = input("¿Es estudiante? (si/no): ")

        nombres.add(nombre)

        # Tupla 
        identificador = (len(personas) + 1, "ID")

        # Diccionario
        persona = {
            "id": identificador,
            "nombre": nombre,
            "edad": edad,
            "es_estudiante": estudiante == "si"
        }

        # Lista
        personas.append(persona)

        print("Persona agregada correctamente")

    elif opcion == "2":
        print("LISTA DE PERSONAS")
        
        # For
        for p in personas:
            print("ID:", p["id"], 
                  "| Nombre:", p["nombre"], 
                  "| Edad:", p["edad"], 
                  "| Estudiante:", p["es_estudiante"])

    elif opcion == "3":
        print("Saliendo del programa...")
        break

    else:
        print("Opción inválida")