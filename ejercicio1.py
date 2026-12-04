def calculartarifatotal(plan, meses):
    if plan == "A":
        valormensual = 40000
        matricula = 0
        if meses >= 6:
            porcentaje = 20
        elif meses >= 3:
            porcentaje = 10
        else:
            porcentaje = 0
    elif plan == "B":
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
    total = subtotal - descuento + matricula
    return total

def cantidadcotizaciones():
    cantidadvalida = False
    cantidadcotizaciones = 0
    while not cantidadvalida:
        try:
            cantidadcotizaciones = int(input("ingrese cantidad de cotizaciones:  "))
            if cantidadcotizaciones > 0:
                cantidadvalida = True
            else:
                print("¡Error! Ingrese un número entero positivo.")
        except ValueError:
            print("¡Error! Ingrese un número entero positivo.")
    return cantidadcotizaciones

def codigosocio():
    codigosocioingresado = ""
    codigovalido = False
    while not codigovalido:
        codigosocioingresado = input("ingrese el codigo de socio: ")
        numero = False
        espacio = False
        for caracter in codigosocioingresado:
            if caracter.isdigit():
                numero = True
            if caracter == " ":
                espacio = True
        if len(codigosocioingresado) >= 6 and not espacio and numero:
            codigovalido = True
        else:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")
    return codigosocioingresado

def plansocio():
    planvalido = False
    planelegido = ""
    while not planvalido:
        planentarda = input("ingrese un plan (A,B o C): ")
        planmayus = planentarda.upper()
        if planmayus in ("A", "B", "C"):
            planelegido = planmayus
            planvalido = True
        else:
            print("¡Plan inválido! Ingrese A, B o C.")
    return planelegido

def mesescontrato():
    mesesvalidos = False
    mesescontratados = 0
    while not mesesvalidos:
        try:
            mesescontratados = int(input("ingrese los meses que va a contratar (1 a 12): "))
            if 1 <= mesescontratados <= 12:
                mesesvalidos = True
            else:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except ValueError:
            print("¡Error! Ingrese un número entero entre 1 y 12.")
    return mesescontratados

totalcotizaciones = cantidadcotizaciones()
contadorvip = 0
contadorregular = 0
montototalcotizado = 0

for numerocotizacion in range(1, totalcotizaciones + 1):
    print(f"--- Cotización {numerocotizacion} ---")
    codigosocios = codigosocio()
    plansocios = plansocio()
    mesescontratos = mesescontrato()

    totalpagar = calculartarifatotal(plansocios, mesescontratos)
    montototalcotizado = montototalcotizado + totalpagar
    
    if totalpagar >= 150000:
        contadorvip = contadorvip + 1
        print(f"Total a pagar: ${totalpagar} - Socio VIP")
    else:
        contadorregular = contadorregular + 1
        print(f"Total a pagar: ${totalpagar} - Socio Regular")
    
print("=== RESUMEN DE COTIZACIONES ===")
print(f"Socios VIP: {contadorvip}")
print(f"Socios regulares: {contadorregular}")
print(f"Monto total cotizado: ${montototalcotizado}")

    


