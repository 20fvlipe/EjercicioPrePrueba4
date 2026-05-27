import os, time
os.system("cls")

espaciosDisponibles = 60
capacidadMax = 60
historial = 0

bandera = True

while bandera:
    print("¡Bienvenido al Sistema de Gestión de espacios del Almacén Industrial!")
    time.sleep(3)
    print("=== MENÚ PRINCIPAL ===")
    print("1. Espacios Disponibles.")
    print("2. Ocupar Espacio.")
    print("3. Liberar Espacio.")
    print("4. Historial de Ocupaciones.")
    print("5. Salir.")

    try:
        opcion = int(input("Ingrese una Opción\n"))
        if opcion == 1:
            print(f"Actualmente hay {espaciosDisponibles} Espacios Disponibles de una Capacidad Máxima de {capacidadMax} Espacios.")
            time.sleep(2)
        elif opcion == 2:
            if espaciosDisponibles == 0:
                print("No hay Espacios Disponibles en este Momento.")
                time.sleep(2)
            else:
                try:
                    cantidadOcupar = int(input("Ingrese la Cantidad de Espacios a Ocupar\n"))
                    if cantidadOcupar <= 0:
                        print("La Cantidad a Ocupar debe ser Mayor a 0.")
                        time.sleep(2)
                    elif cantidadOcupar > espaciosDisponibles:
                        print(f"No hay Capacidad Suficiente. Quedan {espaciosDisponibles} Espacios Disponibles.")
                        time.sleep(2)
                    else:
                        espaciosDisponibles -= cantidadOcupar
                        historial += cantidadOcupar
                        print(f"Se han Ocupado {cantidadOcupar} Espacios.")
                        time.sleep(2)
                except:
                    print("Ingrese un Valor Válido.")
                    time.sleep(2)
        elif opcion == 3:
            if espaciosDisponibles == capacidadMax:
                print("Todos los Espacios están Disponibles, No se puede Liberar.")
                time.sleep(2)
            else:
                try:
                    cantidadLiberar = int(input("Ingrese la Cantidad de Espacios que desea Liberar\n"))
                    if cantidadLiberar <= 0:
                        print("La Cantidad a Liberar debe ser Mayor a 0.")
                        time.sleep(2)
                    elif (espaciosDisponibles + cantidadLiberar) > capacidadMax:
                        print(f"Se ha superado la Capacidad Máxima de {capacidadMax} Espacios.")
                        time.sleep(2)
                        print(f"Actualmente hay {capacidadMax - espaciosDisponibles} Espacios en Uso.")
                        time.sleep(2)
                    else:
                        espaciosDisponibles += cantidadLiberar
                        historial -= cantidadLiberar
                        print(f"Se han Liberado {cantidadLiberar} Espacios.")
                        time.sleep(2)
                except:
                    print("Ingrese un Valor Válido.")
                    time.sleep(2)
        elif opcion == 4:
            print(f"Historial de Uso: {historial}")
            time.sleep(2)
        elif opcion == 5:
            print("Gracias por utilizar nuestro Software, hasta la Próxima.")
            break
        else:
            print("Ingrese una Opción Válida. (1-5)")
            time.sleep(2)
    except:
        print("El Valor Ingresado debe ser Numérico.")
        time.sleep(2)
    


