def mostrarmenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Registrar socio")
    print("2. Buscar socio")
    print("3. Eliminar socio")
    print("4. Actualizar socios VIP")
    print("5. Mostrar socios")
    print("6. Salir")
    print("====================================")

def leeropcion():
    opcionvalida = False
    opcionelegida = 0
    while not opcionvalida:
        try:
            opcionelegida = int(input("Ingrese una opción: "))
            if 1 <= opcionelegida <= 6:
                opcionvalida = True
            else:
                print("¡Opción inválida! Ingrese un número entre 1 y 6.")
        except ValueError:
            print("¡Opción inválida! Ingrese un número entre 1 y 6.")
        return opcionelegida

def validarcodigo(codigo):
    if len(codigo) < 6:
        return False
    numero = False
    for letra in codigo:
        if letra == " ":
            return False
        if letra.isdigit():
            numero = True
    return numero

def validarnombre(nombre):
    if nombre.strip() == "":
        return False
    return True

def validarplan(plan):
    planupper = plan.upper()
    if planupper in ("A", "B", "C"):
        return True
    return False

def validarmesse(meses):
    if type(meses) is int and 1 <= meses <= 12:
        return True
    return False

def calculartotal(plan, meses):
    planmayus = plan.upper()
    if planmayus == "A":
        valormensual = 40000
        matricula = 0
        if meses >= 6:
            porcentaje = 20
        elif meses >= 3:
            porcentaje = 10
        else:
            porcentaje = 0
    elif planmayus == "B":
        valormensual = 32000
        matricula = 10000
        if meses >= 6:
            porcentaje = 20
        elif meses >= 3:
            porcentaje = 10
        else:
            porcentaje = 0
    else:
        valormensual = 25000
        matricula = 10000
        if meses >= 6:
            porcentaje = 12
        elif meses >= 3:
            porcentaje = 5
        else:
            porcentaje = 0

    subtotal = valormensual * meses
    descuento = subtotal * porcentaje // 100
    totalcalculado = subtotal - descuento + matricula
    return totalcalculado

def buscarsocio(lista, codigo):
    codigobuscado = codigo.lower()
    indice = 0
    for socioactual in lista:
        if socioactual["codigo"].lower() == codigobuscado:
            return indice
        indice = indice + 1
    return -1

def restodatos():
    nombre = False
    nombreingresado = ""
    while not nombre:
        nombreingresado = input("Ingrese nombre del socio: ")
        if validarnombre(nombreingresado):
            nombre = True
        else:
            print("¡Nombre inválido! No puede estar vacío.")

    plan = False
    planingresado = ""
    while not plan:
        planingresado = input("Ingrese plan (A, B o C): ")
        if validarplan(planingresado):
            plan = True
        else:
            print("¡Plan inválido! Ingrese A, B o C.")

    meses = False
    mesesingresados = 0
    while not meses:
        try:
            mesesingresados = int(input("Ingrese meses a contratar (1 a 12): "))
            if validarmesse(mesesingresados):
                meses = True
            else:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except ValueError:
            print("¡Error! Ingrese un número entero entre 1 y 12.")

    return nombreingresado, planingresado.upper(), mesesingresados

def registrarsocio(lista):
    codigo = False
    codigoingresado = ""
    while not codigo:
        codigoingresado = input("Ingrese código del socio: ")
        if validarcodigo(codigoingresado):
            codigo = True
        else:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")

    posicionexistente = buscarsocio(lista, codigoingresado)
    if posicionexistente != -1:
        print(f"El código '{codigoingresado}' ya se encuentra registrado.")
        return

    nombresocio, plansocio, mesessocio = restodatos()
    totalsocio = calculartotal(plansocio, mesessocio)

    nuevosocio = {
        "codigo": codigoingresado,
        "nombre": nombresocio,
        "plan": plansocio,
        "meses": mesessocio,
        "total": totalsocio,
        "vip": False
    }
    lista.append(nuevosocio)
    print(f"Socio registrado con éxito. Total a pagar: ${totalsocio}")

def actualizarvip(lista):
    for socio in lista:
        if socio["total"] >= 150000:
            socio["vip"] = True
        else:
            socio["vip"] = False
    print("Estado VIP actualizado.")

def mostrarsocios(lista):
    actualizarvip(lista)
    if len(lista) == 0:
        print("No hay socios registrados.")
        return
    
    print("=== LISTA DE SOCIOS ===")
    for i in range(len(lista)):
        socio = lista[i]
        estadotexto = "VIP" if socio["vip"] else "REGULAR"
        print(f"Código: {socio['codigo']}")
        print(f"Nombre: {socio['nombre']}")
        print(f"Plan: {socio['plan']}")
        print(f"Meses: {socio['meses']}")
        print(f"Total pagado: ${socio['total']}")
        print(f"Estado: {estadotexto}")
        if i < len(lista) - 1:
            print("*" * 40)

def ejecutaropcion(lista, opcion):
    if opcion == 1:
        registrarsocio(lista)
    elif opcion == 2:
        codigobuscar = input("Ingrese código a buscar: ")
        posicion = buscarsocio(lista, codigobuscar)
        if posicion != -1:
            socioencontrado = lista[posicion]
            print(f"Socio encontrado en la posición {posicion}:")
            print(
                f"Código: {socioencontrado['codigo']} | "
                f"Nombre: {socioencontrado['nombre']} | "
                f"Plan: {socioencontrado['plan']} | "
                f"Meses: {socioencontrado['meses']} | "
                f"Total: ${socioencontrado['total']}"
            )
        else:
            print(f"El socio con código '{codigobuscar}' no se encuentra registrado.")
    elif opcion == 3:
        codigoeliminar = input("Ingrese código del socio a eliminar: ")
        posicioneliminar = buscarsocio(lista, codigoeliminar)
        if posicioneliminar != -1:
            listasocios.pop(posicioneliminar)
            print("Socio eliminado correctamente.")
        else:
            print(f"El socio con código '{codigoeliminar}' no se encuentra registrado.")
    elif opcion == 4:
        actualizarvip(lista)
    elif opcion == 5:
        mostrarsocios(lista)

listasocios = []
print("¡Bienvenido al sistema de gestión de socios del Centro Deportivo Activa!")

sistemaenejecucion = True
while sistemaenejecucion:
    mostrarmenu()
    opcionseleccionada = leeropcion()
    if opcionseleccionada == 6:
        sistemaenejecucion = False
        print("¡Gracias por preferir el Centro Deportivo Activa. Vuelva pronto!")
    else:
        ejecutaropcion(listasocios, opcionseleccionada)


    