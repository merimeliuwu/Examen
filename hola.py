#   --- Examendemelmelmel

print(" \t —————————————————————————————————————————— ")
print(" \t             • Bienvenido •")
print(" \t —————————————————————————————————————————— \n")

system = True

precio = 0
stock = 0
stock_plataforma = 0

op = 0

#   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---
juegos = {
    "G001": ["Eclipse Runner", "PC", "accion", "T", True, "NovaStudio"],
    "G002": ["Puzzle Atlas", "Switch", "puzzle", "E", False, "BrightWorks"],
    "G003": ["Sky Legends", "PS5", "aventura", "T", True, "OrionGames"],
    "G004": ["Racing Pulse", "PC", "carreras", "E", True, "VelocityLab"],
    "G005": ["Mystic Farm", "Switch", "simulacion", "E", False, "GreenSeed"],
    "G006": ["Shadow Tactics", "Xbox", "estrategia", "M", False, "IronGate"],
}

inventario = {
    "G001": [9990, 7],
    "G002": [19990, 0],
    "G003": [42990, 3],
    "G004": [14990, 5],
    "G005": [17990, 9],
    "G006": [39990, 2],
}
#   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---


#   ---   MENU

def menu ():
    while True:
        try:
            print(" \t —————————————————————————————————————————— \n")
            print(" \t                  • MENÚ • \n")
            print(" \t  · Ingrese una opcion. ")
            print(" \t  ||| Opcion de 1 a 6 ||| \n")

            print(" \t 1.  Stock de Plataforma")
            print(" \t 2.  Busqueda de Juegos por Rango de Precio")
            print(" \t 3.  Actualizar precio de juego")
            print(" \t 4.  Agregar Juego")
            print(" \t 5.  Eliminar Juego")
            print(" \t 6.  Salir \n")
            print(" \t —————————————————————————————————————————— \n")
            
            op = int(input())
            
            if op >= 1 and op <= 6:
                return op
        except ValueError:
            print(" \t [!] ¡Error!")
            print(" \t · Debe ingresar una opcion válida. \n")

#   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---

#   1 ---   [ OP 1 ]

def stock_plataforma(plataforma):
    total = 0
    for codigo in juegos:
        if juegos[codigo][1].lower() == plataforma.lower():
            total += inventario[codigo][1]

    print(" \t · El total de stock disponibles es:", total)

def op1():
    while True:
        print(" \t —————————————————————————————————————————— \n")
        print(" \t         • Stock de Plataformas • \n")
        print(" \t  · Ingrese nombre de plataforma. ")
        print(" \t —————————————————————————————————————————— \n")

        plataforma = input()

        stock_plataforma(plataforma)
        break

#   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---

#   2 ---   [ OP 2 ]

def busqueda_precio(p_min, p_max):
    lista = []
    for codigo in inventario:
        precio = inventario[codigo][0]
        stock = inventario[codigo][1]
        if precio >= p_min and precio <= p_max and stock != 0:
            titulo = juegos[codigo][0]
            lista.append(titulo + "--" + codigo)

    lista.sort()

    if len(lista) == 0:
        print(" \t [!] ¡Error!")
        print(" \t  · No hay juegos en ese rango de precios.")
    else:
        print(lista)

def op2():
    while True:
        try:
            print(" \t —————————————————————————————————————————— \n")
            print(" \t • Busqueda de Juegos por Rango de Precio • \n")
            print(" \t  · Ingrese precio mínimo: ")
            p_min = int(input())

            print(" \t  · Ingrese precio máximo: ")
            p_max = int(input())

            busqueda_precio(p_min, p_max)
            break
        except ValueError:
            print(" \t [!] ¡Error!")
            print(" \t · Debe ingresar valores enteros !")
        print(" \t —————————————————————————————————————————— \n")

#   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---

#   3 ---   [ OP 3 ]

def buscar_codigo(codigo):
    for cod in inventario:
        if cod.lower() == codigo.lower():
            return True
    return False

def actualizar_precio(codigo, nuevo_precio):
    if buscar_codigo(codigo):
        for cod in inventario:
            if cod.lower() == codigo.lower():
                inventario[cod][0] = nuevo_precio
        return True
    return False

def op3():
    while True:
        try:
            print(" \t —————————————————————————————————————————— \n")
            print(" \t     • Actualizar precio de juego • \n")
            print(" \t  · Ingrese código del juego :")
            codigo = input()

            print(" \t  · Ingrese nuevo precio:")
            nuevo_precio = int(input())

            if actualizar_precio(codigo, nuevo_precio):
                print(" \t  ||| Precio actualizado |||")
            else:
                print(" \t  [!] ¡Error!")
                print(" \t  ||| El código no existe |||")

            print(" \t  · ¿Desea actualizar otro precio? (s/n)")
            resp = input().lower()
            if resp == "n":
                break
        except ValueError:
            print(" \t [!] ¡Error!")
            print(" \t · Debe ingresar un precio válido ! ")
        print(" \t —————————————————————————————————————————— \n")

#   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---

#   4 ---   [ OP 4 ]

#——————————————————————————————————————————————————————————————————————————————————————————————————————————————————————————————
def validar_codigo(codigo):
    if codigo.strip() == "":
        return False
    if buscar_codigo(codigo):
        return False
    return True

def validar_texto(texto):
    if texto.strip() == "":
        return False
    return True

def validar_clasificacion(clasificacion):
    if clasificacion.upper() == "E":
        return True
    if clasificacion.upper() == "T":
        return True
    if clasificacion.upper() == "M":
        return True
    return False

def validar_multiplayer(multiplayer):
    if multiplayer.lower() == "s":
        return True
    if multiplayer.lower() == "n":
        return True
    return False

def validar_precio(precio):
    if precio > 0:
        return True
    return False

def validar_stock(stock):
    if stock >= 0:
        return True
    return False

def agregar_juego(codigo, titulo, plataforma, genero,clasificacion, multiplayer, editor,precio, stock):
    if buscar_codigo(codigo):
        return False
    juegos[codigo] = [
        titulo,
        plataforma,
        genero,
        clasificacion,
        multiplayer,
        editor
    ]
    inventario[codigo] = [
        precio,
        stock
    ]
    return True
#——————————————————————————————————————————————————————————————————————————————————————————————————————————————————————————————

def op4():
    while True:
        try:
            print(" \t —————————————————————————————————————————— \n")
            print(" \t            • Agregar Juego • \n")
            print(" \t · Código : ")
            codigo = input()

            print(" \t · Título : ")
            titulo = input()

            print(" \t · Plataforma : ")
            plataforma = input()

            print(" \t · Género : ")
            genero = input()

            print(" \t · Clasificación : ")
            clasificacion = input()

            print(" \t · ¿Multiplayer? (s/n) ")
            multiplayer = input()

            print(" \t · Editor : ")
            editor = input()

            print(" \t · Precio : ")
            precio = int(input())

            print(" \t · Stock : ")
            stock = int(input())

            if not validar_codigo(codigo):
                print(" \t  [!] ¡Error!")
                print(" \t · Código inválido")
                break
            if not validar_texto(titulo):
                print(" \t  [!] ¡Error!")
                print(" \t · Título inválido")
                break
            if not validar_texto(plataforma):
                print(" \t  [!] ¡Error!")
                print(" \t · Plataforma inválida")
                break
            if not validar_texto(genero):
                print(" \t  [!] ¡Error!")
                print(" \t · Género inválido")
                break
            if not validar_clasificacion(clasificacion):
                print(" \t  [!] ¡Error!")
                print(" \t · Clasificación inválida")
                break
            if not validar_multiplayer(multiplayer):
                print(" \t  [!] ¡Error!")
                print(" \t · Multiplayer inválido")
                break
            if not validar_texto(editor):
                print(" \t  [!] ¡Error!")
                print(" \t · Editor inválido")
                break
            if not validar_precio(precio):
                print(" \t  [!] ¡Error!")
                print(" \t · Precio inválido")
                break
            if not validar_stock(stock):
                print(" \t  [!] ¡Error!")
                print(" \t · Stock inválido")
                break

            if multiplayer.lower() == "s":
                multiplayer = True
            else:
                multiplayer = False

            if agregar_juego(codigo, titulo, plataforma, genero,clasificacion, multiplayer,editor, precio, stock):
                print(" \t  ||| Juego agregado ||| ")
            else:
                print(" \t  [!] ¡Error!")
                print(" \t  ||| El código ya existe ||| ")
            break
        except ValueError:
            print(" \t  [!] ¡Error!")
            print(" \t · Precio y stock deben ser números enteros ! ")
        print(" \t —————————————————————————————————————————— \n")

#   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---

#   5 ---   [ OP 5 ]

def eliminar_juego(codigo):
    if buscar_codigo(codigo):
        for cod in inventario:
            if cod.lower() == codigo.lower():
                del inventario[cod]
                del juegos[cod]
                return True
    return False

def op5():
    print(" \t —————————————————————————————————————————— \n")
    print(" \t           • Eliminar Juego • \n")
    print(" \t · Código :")
    codigo = input()
    if eliminar_juego(codigo):
        print(" \t  ||| Juego eliminado ||| ")
    else:
        print(" \t  [!] ¡Error!")
        print(" \t  ||| El código no existe ||| ")
    print(" \t —————————————————————————————————————————— \n")

#   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---

#   6 ---   [ OP 6 ]

def op6():
    print(" \t ——————————————————————————————————————————————————————— ")
    print(" \t             • Hasta la próxima •")
    print(" \t · Gracias por utilizar nuestro software.")
    print(" \t ——————————————————————————————————————————————————————— \n")
    system = False

#   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---   ---

while True:

    op = menu()

    if op == 1:
        op1()
    elif op == 2:
        op2()
    elif op == 3:
        op3()
    elif op == 4:
        op4()
    elif op == 5:
        op5()
    elif op == 6:
        op6()
        break


# --- PROFE TERMINE ayuda porfa estoy enferma xd
