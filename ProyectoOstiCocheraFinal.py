#Mostrar el menú principal
placas=[]
marcas=[]
tipos=[]
colores=[]
lugares=[]
espacio=0
lugar=0
cont=0
while True:
 print("BIENVENIDOS A LA OSTICOCHERA")
 print("---//Menú Principal//---")
 print(" ")
 print("1. Agregar auto a la cochera")
 print("2. Mostrar los autos de la cochera")
 print("3. Ver precios de tarifa")
 print("4. Dar salida a un auto")
 print("5. Ingresar auto en un lugar concreto")
 print("6. Salir del programa")
 print(" ")
#R1. Permitir al usuario ingresar una opción del menú
 opMenu=int(input("Ingresa una opción por su número: "))
 if opMenu ==1:
    if espacio>4:
         print(" ") 
         print("¡No hay espacio suficiente en la cochera!")
         print(" ") 
    else:
#R2. Permitir al usuario ingresar autos a la cochera.
         print(" ")
         print("--//Agregar auto a la cochera//--")
         print(" ")
         placa=input("Ingresa los 5 dígitos de las palcas: ")
         marca=input("Ingresa la marca del auto: ")
         tipo=input("Ingresa el tipo del auto: ")
         color=input("Ingresa el color del auto: ")
         cont=cont+1
         lugar=lugar+1
         espacio=espacio+1
#R3. Permitir al usuario separar y guardar la información por ciertas características.
         placas.append(placa)
         marcas.append(marca)
         tipos.append(tipo)
         colores.append(color)
         lugares.append(lugar)
         print(" ")
         print("--//Auto agregado a la cochera//--")
         print(f"Su lugar es el número:",lugar)
         print(" ")  
 elif opMenu ==2:
#R4. Permitir al usuario ver el registro de autos en la cochera.
     print(" ")
     print("--//Mostrar los autos de la cochera//--")
     if lugar==0 or cont==0:
         print(" ")
         print("¡No hay autos en la cochera!")
         print(" ")
     else:
        if cont==1:
                print(" ")
                print("Auto en el lugar:",lugares[0])
                print("Placa:",placas[0])
                print("Marca:",marcas[0])
                print("Tipo:",tipos[0])
                print("Color:",colores[0])
                print(" ")
        elif cont==2:
            print(" ")
            print("Auto en el lugar:",lugares[0])
            print("Placa:",placas[0])
            print("Marca:",marcas[0])
            print("Tipo:",tipos[0])
            print("Color:",colores[0])
            print(" ")
            print("Auto en el lugar:",lugares[1])
            print("Placa:",placas[1])
            print("Marca:",marcas[1])
            print("Tipo:",tipos[1])
            print("Color:",colores[1])
            print(" ")
        elif cont==3:
            print(" ")
            print("Auto en el lugar:",lugares[0])
            print("Placa:",placas[0])
            print("Marca:",marcas[0])
            print("Tipo:",tipos[0])
            print("Color:",colores[0])
            print(" ")
            print("Auto en el lugar:",lugares[1])
            print("Placa:",placas[1])
            print("Marca:",marcas[1])
            print("Tipo:",tipos[1])
            print("Color:",colores[1])
            print(" ")
            print("Auto en el lugar:",lugares[2])
            print("Placa:",placas[2])
            print("Marca:",marcas[2])
            print("Tipo:",tipos[2])
            print("Color:",colores[2])
            print(" ")
        elif cont==4:
            print(" ")
            print("Auto en el lugar:",lugares[0])
            print("Placa:",placas[0])
            print("Marca:",marcas[0])
            print("Tipo:",tipos[0])
            print("Color:",colores[0])
            print(" ")
            print("Auto en el lugar:",lugares[1])
            print("Placa:",placas[1])
            print("Marca:",marcas[1])
            print("Tipo:",tipos[1])
            print("Color:",colores[1])
            print(" ")
            print("Auto en el lugar:",lugares[2])
            print("Placa:",placas[2])
            print("Marca:",marcas[2])
            print("Tipo:",tipos[2])
            print("Color:",colores[2])
            print(" ")
            print("Auto en el lugar:",lugares[3])
            print("Placa:",placas[3])
            print("Marca:",marcas[3])
            print("Tipo:",tipos[3])
            print("Color:",colores[3])
            print(" ")
        elif cont==5:
            print(" ")
            print("Auto en el lugar:",lugares[0])
            print("Placa:",placas[0])
            print("Marca:",marcas[0])
            print("Tipo:",tipos[0])
            print("Color:",colores[0])
            print(" ")
            print("Auto en el lugar:",lugares[1])
            print("Placa:",placas[1])
            print("Marca:",marcas[1])
            print("Tipo:",tipos[1])
            print("Color:",colores[1])
            print(" ")
            print("Auto en el lugar:",lugares[2])
            print("Placa:",placas[2])
            print("Marca:",marcas[2])
            print("Tipo:",tipos[2])
            print("Color:",colores[2])
            print(" ")
            print("Auto en el lugar:",lugares[3])
            print("Placa:",placas[3])
            print("Marca:",marcas[3])
            print("Tipo:",tipos[3])
            print("Color:",colores[3])
            print(" ")
            print("Auto en el lugar:",lugares[4])
            print("Placa:",placas[4])
            print("Marca:",marcas[4])
            print("Tipo:",tipos[4])
            print("Color:",colores[4])
            print(" ")
 elif opMenu ==3:
#R5. Permitir al usuario poder ver los costes de tarifa.
     print(" ")
     print("--//Ver precios de tarifa//--")
     print(" ")
     print("10 min --> $5")
     print("30 min --> $15")
     print("1 hr --> $30")
     print("Cada hora extra + $10")
     print(" ")
 elif opMenu ==4:
#R6. Permitir al usuario eliminar un auto pidiendo su n° de lugar.
     print(" ")
     print("--//Dar salida a un auto//--")
     print(" ")
     buscarLugar=int(input("Ingresa su número de lugar: "))
     ind=0
     if buscarLugar==1:
#R7. Permitir al usuario ingresar las características del auto y la cantidad de min y hr para dar salida.
        print(" ")
        print("Placa:",placas[ind])
        print("Marca:",marcas[ind])
        print("Tipo:",tipos[ind])
        print("Color:",colores[ind])
        print(" ")
        placasBorrar=input("Ingresa la placa: ")
        marcasBorrar=input("Ingresa la marca: ")
        tiposBorrar=input("Ingresa el tipo: ")
        coloresBorrar=input("Ingresa el color: ")
        print(" ")
        tiempoMin=int(input("Ingresa la cantidad de minutos: "))
        tiempoHr=int(input("Ingresa la cantidad de horas: "))
        print(" ")
#R8. El sistema deberá calcular el costo de tarifa.
        if tiempoHr==0 or tiempoHr==1:
            tarifa=(tiempoMin*.5)+(tiempoHr*30)
        else:
            tarifa=(tiempoMin*.5)+(tiempoHr*30+(tiempoHr*10-10))
        print(f"El costo de tarifa es de: $",tarifa)
#R9. Permitir al usuario ingresar una cantidad de dinero suficiente para pagar.
        pago=int(input("Ingresa la cantidad a pagar: "))
        if pago==tarifa or pago>tarifa:
            cambio=pago-tarifa
            print(" ")
            print("¡Gracias por su preferencia!")
            print(f"Su cambio fue de: $",cambio)
            print(" ")
#R10. Permitir al sistema eliminar el registro del auto, como también el espacio y lugar que ocupaba.
            buscarLugar=buscarLugar-1
            placas.remove(placasBorrar)
            marcas.remove(marcasBorrar)
            tipos.remove(tiposBorrar)
            colores.remove(coloresBorrar)
            lugares.pop(ind)
            cont=cont-1
            lugar=lugar-1
            espacio=espacio-1
        else:
             print(" ")
             print("¡Cantidad insuficiente! intenta de nuevo")
             print(" ")
     elif buscarLugar==2:
         ind=ind+1
         print(" ")
         print("Placa:",placas[ind])
         print("Marca:",marcas[ind])
         print("Tipo:",tipos[ind])
         print("Color:",colores[ind])
         print(" ")
         placasBorrar=input("Ingresa la placa: ")
         marcasBorrar=input("Ingresa la marca: ")
         tiposBorrar=input("Ingresa el tipo: ")
         coloresBorrar=input("Ingresa el color: ")
         print(" ")
         tiempoMin=int(input("Ingresa la cantidad de minutos: "))
         tiempoHr=int(input("Ingresa la cantidad de horas: "))
         print(" ")
         if tiempoHr==0 or tiempoHr==1:
            tarifa=(tiempoMin*.5)+(tiempoHr*30)
         else:
            tarifa=(tiempoMin*.5)+(tiempoHr*30+(tiempoHr*10-10))
         print(f"El costo de tarifa es de: $",tarifa)
         pago=int(input("Ingresa la cantidad a pagar: "))
         if pago==tarifa or pago>tarifa:
            cambio=pago-tarifa
            print(" ")
            print("¡Gracias por su preferencia!")
            print(f"Su cambio fue de: $",cambio)
            print(" ")
            placas.remove(placasBorrar)
            marcas.remove(marcasBorrar)
            tipos.remove(tiposBorrar)
            colores.remove(coloresBorrar)
            lugares.pop(ind)
            cont=cont-1
            lugar=lugar-1
            espacio=espacio-1
         else:
             print(" ")
             print("¡Cantidad insuficiente! intenta de nuevo")
             print(" ")
     elif buscarLugar==3:
         ind=ind+2
         print(" ")
         print("Placa:",placas[2])
         print("Marca:",marcas[2])
         print("Tipo:",tipos[2])
         print("Color:",colores[2])
         print(" ")
         placasBorrar=input("Ingresa la placa: ")
         marcasBorrar=input("Ingresa la marca: ")
         tiposBorrar=input("Ingresa el tipo: ")
         coloresBorrar=input("Ingresa el color: ")
         print(" ")
         tiempoMin=int(input("Ingresa la cantidad de minutos: "))
         tiempoHr=int(input("Ingresa la cantidad de horas: "))
         print(" ")
         if tiempoHr==0 or tiempoHr==1:
            tarifa=(tiempoMin*.5)+(tiempoHr*30)
         else:
            tarifa=(tiempoMin*.5)+(tiempoHr*30+(tiempoHr*10-10))
         print(f"El costo de tarifa es de: $",tarifa)
         pago=int(input("Ingresa la cantidad a pagar: "))
         if pago==tarifa or pago>tarifa:
            cambio=pago-tarifa
            print(" ")
            print("¡Gracias por su preferencia!")
            print(f"Su cambio fue de: $",cambio)
            print(" ")
            placas.remove(placasBorrar)
            marcas.remove(marcasBorrar)
            tipos.remove(tiposBorrar)
            colores.remove(coloresBorrar)
            lugares.pop(ind)
            cont=cont-1
            lugar=lugar-1
            espacio=espacio-1
         else:
             print(" ")
             print("¡Cantidad insuficiente! intenta de nuevo")
             print(" ")
     elif buscarLugar==4:
         ind=ind+3
         print(" ")
         print("Placa:",placas[3])
         print("Marca:",marcas[3])
         print("Tipo:",tipos[3])
         print("Color:",colores[3])
         print(" ")
         placasBorrar=input("Ingresa la placa: ")
         marcasBorrar=input("Ingresa la marca: ")
         tiposBorrar=input("Ingresa el tipo: ")
         coloresBorrar=input("Ingresa el color: ")
         print(" ")
         tiempoMin=int(input("Ingresa la cantidad de minutos: "))
         tiempoHr=int(input("Ingresa la cantidad de horas: "))
         print(" ")
         if tiempoHr==0 or tiempoHr==1:
            tarifa=(tiempoMin*.5)+(tiempoHr*30)
         else:
            tarifa=(tiempoMin*.5)+(tiempoHr*30+(tiempoHr*10-10))
         print(f"El costo de tarifa es de: $",tarifa)
         pago=int(input("Ingresa la cantidad a pagar: "))
         if pago==tarifa or pago>tarifa:
            print(" ")
            cambio=pago-tarifa
            print("¡Gracias por su preferencia!")
            print(f"Su cambio fue de: $",cambio)
            print(" ")
            placas.remove(placasBorrar)
            marcas.remove(marcasBorrar)
            tipos.remove(tiposBorrar)
            colores.remove(coloresBorrar)
            lugares.pop(ind)
            cont=cont-1
            lugar=lugar-1
            espacio=espacio-1
         else:
             print(" ")
             print("¡Cantidad insuficiente! intenta de nuevo")
             print(" ")
     elif buscarLugar==5:
         ind=ind+4
         print(" ")
         print("Placa:",placas[4])
         print("Marca:",marcas[4])
         print("Tipo:",tipos[4])
         print("Color:",colores[4])
         print(" ")
         placasBorrar=input("Ingresa la placa: ")
         marcasBorrar=input("Ingresa la marca: ")
         tiposBorrar=input("Ingresa el tipo: ")
         coloresBorrar=input("Ingresa el color: ")
         print(" ")
         tiempoMin=int(input("Ingresa la cantidad de minutos: "))
         tiempoHr=int(input("Ingresa la cantidad de horas: "))
         print(" ")
         if tiempoHr==0 or tiempoHr==1:
            tarifa=(tiempoMin*.5)+(tiempoHr*30)
         else:
            tarifa=(tiempoMin*.5)+(tiempoHr*30+(tiempoHr*10-10))
         print(f"El costo de tarifa es de: $",tarifa)
         pago=int(input("Ingresa la cantidad a pagar: "))
         if pago==tarifa or pago>tarifa:
            cambio=pago-tarifa
            print(" ")
            print("¡Gracias por su preferencia!")
            print(f"Su cambio fue de: $",cambio)
            print(" ")
            placas.remove(placasBorrar)
            marcas.remove(marcasBorrar)
            tipos.remove(tiposBorrar)
            colores.remove(coloresBorrar)
            lugares.pop(ind)
            cont=cont-1
            lugar=lugar-1
            espacio=espacio-1
         else:
             print(" ")
             print("¡Cantidad insuficiente! intenta de nuevo")
             print(" ")
     else:
         print("¡No hay autos registrados en ese lugar!")
 elif opMenu ==6:
#R12. Permitir al usuario salir del sistema.
     print("Saliendo del programa w...")
     print(" ")
     break
 elif opMenu==5:
    if espacio>4:
        print(" ") 
        print("¡No hay espacio suficiente en la cochera!")
        print(" ")
    else:
#R11. Permitir al usuario ingresar un auto en una posición específica.
        print(" ")
        print("--//Ingresar auto en un lugar concreto//--")
        print(" ")
        ("--//Ingresar auto en un lugar concreto//--")
        print(" ")
        placaEsp=input("Ingresa los 5 dígitos de las palcas: ")
        marcaEsp=input("Ingresa la marca del auto: ")
        tipoEsp=input("Ingresa el tipo del auto: ")
        colorEsp=input("Ingresa el color del auto: ")
        print(" ")
        lugarEsp=int(input("Ingresa el n° de lugar: "))
        ewe=lugarEsp-1
        lugares.insert(ewe,lugarEsp)
        placas.insert(ewe,placaEsp)
        marcas.insert(ewe,marcaEsp)
        tipos.insert(ewe,tipoEsp)
        colores.insert(ewe,colorEsp)
        cont=cont+1
        lugar=lugar+1
        espacio=espacio+1
        print(" ")
        print("--//Auto agregado a la cochera//--")
        print(f"Su lugar es el número:",lugarEsp)
        print(" ")
 else:
    print(" ")
    print("¡Opción no válida! intenta de nuevo.")
    print(" ")




