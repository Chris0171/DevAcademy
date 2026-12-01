import os

# ? Ejercicio 1. Menú de Opciones
def menu():
    opcion = -1
    
    print ("------------------------ Menú de opciones -------------------------")
    print ("1. Dibujar áreas de perfiles y puntos de paso")
    print ("2. Mostrar información estadística de los perfiles y puntos de paso")
    print ("3. Exportar a un fichero información de perfiles de grava o tierra")
    print ("4. Procesar y visualizar el resumen de volúmenes y costes")
    print ("5. Mostrar cota de rasante media de perfiles según su categoría")
    print ("0. Salir del programa")
    print ("-------------------------------------------------------------------")
    
    while opcion < 0 or opcion > 5:
        opcion = int(input("Seleccione una opcion (0-5): "))
        
        if opcion < 0 or opcion > 5:
            print("La opción introducida es incorrecta.")

    return opcion

# ? Ejercicio 3. Leer y filtrar datos
def leer_filtrar_datos(nombre_fichero):
    lpk = []
    lad = []
    lat = []
    lm = []
    lcr = []
    
    perfiles_descartados = 0
    
    if os.path.exists(nombre_fichero):
        file = open(nombre_fichero, "r")
        
        # ! Leer e ignorar linea de cabecera
        cabecera = file.readline() # Con esta variable no hacemos nada
        
        numero_linea = 0
        print("===================================================")
        print("   SISTEMA DE CÁLCULO DE MOVIMIENTO DE TIERRAS")
        print("===================================================")
        for linea in file:
            numero_linea += 1
            
            datos = linea.strip().split(";")
            
            if len(datos) == 5:
                pk = float(datos[0])
                area_desmonte = float(datos[1])
                area_terraplen = float(datos[2])
                material = datos[3]
                cota = float(datos[4])
            if pk < 0 or area_desmonte < 0 or area_terraplen < 0:
                perfiles_descartados += 1
                
                print("Perfil", numero_linea,
                      "descartado por inconsistencia numérica.")
            else: 
                lpk.append(pk)
                lad.append(area_desmonte)
                lat.append(area_terraplen)
                lm.append(material)
                lcr.append(cota)
        
        file.close()
        
        print("En total, se han descartado", perfiles_descartados,
              "perfiles.")
        print("Datos leídos y filtrados correctamente desde", 
              nombre_fichero, ".")
        
        resultado = (lpk, lad, lat, lm, lcr) # Una tupla
        
    else:
        print("Error: no se encuentra el fichero ", nombre_fichero)
        
        resultado = None
    
    return resultado





# ? Funcion para dibujar las gráficas. 
def dibujar_graficas(lpk, lad, lat, lcr):
    """
    Dibuja en una sola ventana dos subgráficas alineadas:
    1. Perfil topográfico de elevación del terreno (m.s.n.m.).
    2. Áreas de desmonte, terraplén y puntos de paso (m²).
    """

    import matplotlib.pyplot as plt

    # El terraplén se dibuja hacia abajo, por eso se cambia de signo.
    lat_negativa = []

    for a in lat:
        lat_negativa.append(-a)

    # Puntos de paso.
    pk_paso = []

    for i in range(len(lpk)):

        if lad[i] == 0 and lat[i] == 0:
            pk_paso.append(lpk[i])

    y_paso = [0] * len(pk_paso)

    # Crear figura con dos subgráficas alineadas.
    fig, (ax1, ax2) = plt.subplots(
        2, 1, figsize=(10, 7), sharex=True
    )

    # Gráfica 1: cota de rasante.
    ax1.plot(
        lpk, lcr,
        color="darkgreen",
        linewidth=1.8,
        label="Cota de rasante"
    )

    ax1.set_title(
        "Cota de rasante de la carretera a lo largo del trazado"
    )

    ax1.set_ylabel("Cota de rasante (m.s.n.m.)")
    ax1.legend(loc="upper right")
    ax1.grid(alpha=0.3)

    # Gráfica 2: áreas.
    ax2.fill_between(
        lpk, lad, 0,
        color="seagreen",
        label="Desmonte"
    )

    ax2.fill_between(
        lpk, lat_negativa, 0,
        color="saddlebrown",
        label="Terraplén"
    )

    ax2.plot(
        pk_paso, y_paso,
        "o",
        color="black",
        label="Puntos de paso"
    )

    ax2.axhline(0, color="black", linewidth=0.8)

    ax2.set_title(
        "Áreas de las secciones a lo largo del trazado"
    )

    ax2.set_xlabel("Punto kilométrico (m)")
    ax2.set_ylabel("Área (m²)")
    ax2.legend(loc="upper right")
    ax2.grid(alpha=0.3)

    plt.tight_layout()
    plt.show()


def principal():
    datos_filtrados = leer_filtrar_datos("perfiles.txt")
    
    
    if datos_filtrados is not None:
        lkp = datos_filtrados[0]
        lad = datos_filtrados[1]
        lat = datos_filtrados[2]
        lm = datos_filtrados[3]
        lcr = datos_filtrados[4]
        
        opcion = -1
        
        while opcion != 0:
            opcion = menu()
            
            if opcion == 1:
                dibujar_graficas(lkp, lad, lat, lcr)
            if opcion == 2:
                print("TODO: Opcion 2")
            if opcion == 3:
                print("TODO: Opcion 3")
            if opcion == 4:
                print("TODO: Opcion 4")
            if opcion == 5:
                print("TODO: Opcion 5")
        
        
    
    
principal()