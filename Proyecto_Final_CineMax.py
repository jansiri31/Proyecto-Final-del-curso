
cartelera = {
        "Lunes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "2:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "4:30 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 3, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "5:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 5, "horario": "8:00 pm", "formato": "CXC"},
    ],
    "Martes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "5:00 pm", "formato": "4DX"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 1, "horario": "7:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 5, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "El Final", "sala": 4, "horario": "9:00 pm", "formato": "Normal"},
    ],
    "Miércoles": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "2:30 pm", "formato": "CXC"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "7:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 2, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "8:30 pm", "formato": "4DX"},
    ],
    "Jueves": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 2, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 3, "horario": "3:30 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 4, "horario": "8:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "2:00 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 5, "horario": "5:30 pm", "formato": "CXC"},
    ],
    "Viernes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 5, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 4, "horario": "7:00 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "5:30 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 3, "horario": "9:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 2, "horario": "2:30 pm", "formato": "4DX"},
    ],
    "Sábado": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 5, "horario": "8:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "4:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "7:30 pm", "formato": "CXC"},
    ],
    "Domingo": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "2:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "7:00 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "8:30 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
    ],
    
}

dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
filas = ["A", "B", "C", "D", "E"]

asientos = {}
funciones = {}
nombres = {}

def crear_sala():
    sala = []
    for i in range(5):
        fila = []
        for j in range(6):
            fila.append(".")
        sala.append(fila)
    return sala

for dia in cartelera:
    for funcion in cartelera[dia]:
        clave = f"{dia}-{funcion['sala']}-{funcion['horario']}"
        asientos[clave] = crear_sala()
        funciones[clave] = funcion


def pedir_dia():
    dia = input("Dia de la semana: ").strip().capitalize()
    if dia == "Miercoles":
        dia = "Miércoles"
    if dia == "Sabado":
        dia = "Sábado"
    if dia in dias:
        return dia
    else:
        print("Ese dia no existe.")
        return None


def pedir_funcion():
    dia = pedir_dia()
    if dia == None:
        return None
    sala = input("Sala (1-5): ").strip()
    horario = input("Horario (ejemplo 2:00 pm): ").strip().lower()
    clave = f"{dia}-{sala}-{horario}"
    if clave in asientos:
        return clave
    else:
        print("Ese dia no hay funcion en esa sala y horario.")
        return None


def ver_cartelera():
    dia = pedir_dia()
    if dia == None:
        return
    print(f"\nCartelera del {dia}:")
    for funcion in cartelera[dia]:
        print(f"Sala {funcion['sala']} - {funcion['horario']} - {funcion['pelicula']} ({funcion['formato']})")


def mostrar_matriz(clave):
    funcion = funciones[clave]
    print(f"\n{funcion['pelicula']} - Formato {funcion['formato']}")
    print("   1 2 3 4 5 6")
    sala = asientos[clave]
    for i in range(5):
        linea = filas[i] + "  "
        for asiento in sala[i]:
            linea = linea + asiento + " "
        print(linea)


def mostrar_asientos():
    clave = pedir_funcion()
    if clave != None:
        mostrar_matriz(clave)


def ver_disponibilidad():
    dia = pedir_dia()
    if dia == None:
        return
    print(f"\nDisponibilidad del {dia}:")
    for funcion in cartelera[dia]:
        clave = f"{dia}-{funcion['sala']}-{funcion['horario']}"
        ocupados = 0
        for fila in asientos[clave]:
            for asiento in fila:
                if asiento == "X":
                    ocupados = ocupados + 1
        libres = 30 - ocupados
        porcentaje = ocupados / 30 * 100
        print(f"Sala {funcion['sala']} - {funcion['horario']} - {funcion['pelicula']}: {libres} libres, {ocupados} ocupados ({porcentaje:.1f}% ocupado)")

def asiento_valido(texto):
    if len(texto) != 2:
        return False
    if texto[0] not in filas:
        return False
    if texto[1] not in "123456":
        return False
    return True


def reservar():
    clave = pedir_funcion()
    if clave == None:
        return
    mostrar_matriz(clave)
    texto = input("Asiento que desea (ejemplo C3): ").strip().upper()
    if not asiento_valido(texto):
        print("Ese asiento no existe en la sala.")
        return
    fila = filas.index(texto[0])
    columna = int(texto[1]) - 1
    if asientos[clave][fila][columna] == "X":
        print("Ese asiento ya esta ocupado.")
    else:
        nombre = input("Nombre de quien reserva: ")
        asientos[clave][fila][columna] = "X"
        nombres[f"{clave}-{texto}"] = nombre
        funcion = funciones[clave]
        print(f"Reserva confirmada para {nombre}: asiento {texto}, {funcion['pelicula']} ({funcion['formato']}).")


def cancelar():
    clave = pedir_funcion()
    if clave == None:
        return
    texto = input("Asiento a cancelar (ejemplo C3): ").strip().upper()
    if not asiento_valido(texto):
        print("Ese asiento no existe en la sala.")
        return
    fila = filas.index(texto[0])
    columna = int(texto[1]) - 1
    if asientos[clave][fila][columna] == ".":
        print("Ese asiento no esta reservado, no hay nada que cancelar.")
    else:
        asientos[clave][fila][columna] = "."
        del nombres[f"{clave}-{texto}"]
        print(f"Reserva del asiento {texto} cancelada.")



opcion = ""
while opcion != "6":
    print("\n===== CineMax - Sistema de Reservas =====")
    print("1. Ver cartelera de un día")
    print("2. Mostrar asientos de una función")
    print("3. Reservar asiento")
    print("4. Cancelar reserva")
    print("5. Ver disponibilidad")
    print("6. Salir")
    opcion = input("Seleccione una opción: ").strip()

    if opcion == "1":
        ver_cartelera()
    elif opcion == "2":
        mostrar_asientos()
    elif opcion == "3":
        reservar()
    elif opcion == "4":
        cancelar()
    elif opcion == "5":
        ver_disponibilidad()
    elif opcion == "6":
        print("Gracias por usar CineMax. Hasta luego!")
    else:
        print("Opcion no valida.")


