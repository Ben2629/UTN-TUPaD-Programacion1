#Ejercicio 1
nombre = input("Cliente: ")
# Validamos que no esté vacío y que sean solo letras
while nombre == "" or not nombre.isalpha():
    print("Error: El nombre no puede estar vacío y solo debe contener letras.")
    nombre = input("Cliente: ")

cantidad_str = input("Cantidad de productos a comprar: ")
while not cantidad_str.isdigit() or int(cantidad_str) <= 0:
    print("Error: Ingrese un número entero positivo mayor a 0.")
    cantidad_str = input("Cantidad de productos a comprar: ")

cantidad_productos = int(cantidad_str)
total_sin_descuento = 0
total_con_descuento = 0
for i in range(1, cantidad_productos + 1):
    print(f"\nProducto {i}")
    precio_str = input("Precio: ")
    while not precio_str.isdigit():
        print("Error: El precio debe ser un número entero.")
        precio_str = input("Precio: ")
    precio = int(precio_str)
    tiene_descuento = input("¿Tiene descuento? (S/N): ").lower()
    while tiene_descuento != "s" and tiene_descuento != "n":
        print("Error: Responda con 'S' para Sí o 'N' para No.")
        tiene_descuento = input("¿Tiene descuento? (S/N): ").lower()
    total_sin_descuento = total_sin_descuento + precio
    
    if tiene_descuento == "s":
        precio_final = precio * 0.90
        total_con_descuento = total_con_descuento + precio_final
    else:
        total_con_descuento = total_con_descuento + precio
ahorro_total = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad_productos

print("\n" + "-"*30)
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro total: ${ahorro_total:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")
print("-"*30)

#Ejercicio 2
#Usuario y contraseña
usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso_concedido = False

#Bucles
while intentos < 3 and acceso_concedido == False:
    intentos = intentos + 1
    print(f"--- Intento {intentos}/3 ---")
    
    user = input("Usuario: ")
    password = input("Clave: ")
    
    if user == usuario_correcto and password == clave_correcta:
        print("Acceso concedido.")
        acceso_concedido = True
    else:
        print("Error: credenciales inválidas.")

#Fallos y bloque
if acceso_concedido == False:
    print("Cuenta bloqueada.")
else:
    opcion = ""
    while opcion != "4":
        print("\n1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
        opcion = input("Opción: ")
        
        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
        else:
            if opcion == "1":
                print("Estado: Inscripto")
                
            elif opcion == "2":
                nueva = input("Nueva clave: ")
                if len(nueva) < 6:
                    print("Error: mínimo 6 caracteres.")
                else:
                    confirma = input("Confirme clave: ")
                    if nueva == confirma:
                        clave_correcta = nueva
                        print("Clave cambiada con éxito.")
                    else:
                        print("Error: las claves no coinciden.")
                        
            elif opcion == "3":
                print("Mensaje: ¡Seguí adelante, vas por buen camino!")
                
            elif opcion == "4":
                print("Saliendo...")
                
            else:
                print("Error: opción fuera de rango.")

# Ejercicico 3
operador = input("Nombre del operador: ")
while not operador.isalpha() or operador == "":
    print("Error: Solo letras.")
    operador = input("Nombre del operador: ")

# Turnos
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

#Menú
opcion = ""
while opcion != "5":
    print(f"\n--- AGENDA DE {operador} ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    
    opcion = input("Seleccione opción: ")
    
    if not opcion.isdigit():
        print("Error: Ingrese un número.")
        continue

    if opcion == "1":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")
        if dia == "1" or dia == "2":
            paciente = input("Nombre del paciente: ")
            while not paciente.isalpha():
                print("Error: Solo letras.")
                paciente = input("Nombre del paciente: ")
            
            if dia == "1":
                if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                    print("Error: El paciente ya tiene un turno este día.")
                elif lunes1 == "": lunes1 = paciente
                elif lunes2 == "": lunes2 = paciente
                elif lunes3 == "": lunes3 = paciente
                elif lunes4 == "": lunes4 = paciente
                else: print("Día Lunes lleno.")
            else:
                if paciente == martes1 or paciente == martes2 or paciente == martes3:
                    print("Error: El paciente ya tiene un turno este día.")
                elif martes1 == "": martes1 = paciente
                elif martes2 == "": martes2 = paciente
                elif martes3 == "": martes3 = paciente
                else: print("Día Martes lleno.")
        else:
            print("Día inválido.")

    elif opcion == "2":
        dia = input("Elegir día (1=Lunes, 2=Martes): ")
        paciente = input("Nombre del paciente a cancelar: ")
        if dia == "1":
            if lunes1 == paciente: lunes1 = ""
            elif lunes2 == paciente: lunes2 = ""
            elif lunes3 == paciente: lunes3 = ""
            elif lunes4 == paciente: lunes4 = ""
            else: print("Paciente no encontrado.")
        elif dia == "2":
            if martes1 == paciente: martes1 = ""
            elif martes2 == paciente: martes2 = ""
            elif martes3 == paciente: martes3 = ""
            else: print("Paciente no encontrado.")

    elif opcion == "3":
        dia = input("¿Qué día desea ver? (1=Lunes, 2=Martes): ")
        if dia == "1":
            print(f"Turno 1: {lunes1 if lunes1 != '' else '(libre)'}")
            print(f"Turno 2: {lunes2 if lunes2 != '' else '(libre)'}")
            print(f"Turno 3: {lunes3 if lunes3 != '' else '(libre)'}")
            print(f"Turno 4: {lunes4 if lunes4 != '' else '(libre)'}")
        elif dia == "2":
            print(f"Turno 1: {martes1 if martes1 != '' else '(libre)'}")
            print(f"Turno 2: {martes2 if martes2 != '' else '(libre)'}")
            print(f"Turno 3: {martes3 if martes3 != '' else '(libre)'}")

    elif opcion == "4":
        occ_lunes = 0
        if lunes1 != "": occ_lunes += 1
        if lunes2 != "": occ_lunes += 1
        if lunes3 != "": occ_lunes += 1
        if lunes4 != "": occ_lunes += 1
        
        occ_martes = 0
        if martes1 != "": occ_martes += 1
        if martes2 != "": occ_martes += 1
        if martes3 != "": occ_martes += 1
        
        print(f"Lunes: {occ_lunes} ocupados, {4 - occ_lunes} libres.")
        print(f"Martes: {occ_martes} ocupados, {3 - occ_martes} libres.")
        
        if occ_lunes > occ_martes:
            print("Día con más turnos: Lunes")
        elif occ_martes > occ_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate en cantidad de turnos.")

    elif opcion == "5":
        print("Cerrando sistema...")
    else:
        print("Opción inválida.")

#Ejercico 4
#Bienvenida
nombre_agente = input("Nombre del agente: ")
while not nombre_agente.isalpha() or nombre_agente == "":
    print("Error: El nombre solo debe contener letras.")
    nombre_agente = input("Nombre del agente: ")

#VAriables
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
racha_forzar = 0

print(f"\nBienvenido Agente {nombre_agente}. La bóveda te espera.")

#Bucle
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    
    if alarma == True and tiempo <= 3:
        print("\n--- ¡SISTEMA BLOQUEADO POR ALARMA! ---")
        break 
    print(f"\nESTADO: Energía: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3")
    if alarma:
        print("¡ALARMA ACTIVA!")
    
    print("1. Forzar cerradura (-20 E, -2 T)")
    print("2. Hackear panel (-10 E, -3 T)")
    print("3. Descansar (+15 E, -1 T)")
    
    opcion = input("Elija una acción: ")
    while not opcion.isdigit():
        print("Error: Ingrese un número.")
        opcion = input("Elija una acción: ")

    if opcion == "1":
        energia = energia - 20
        tiempo = tiempo - 2
        racha_forzar = racha_forzar + 1

        if racha_forzar == 3:
            alarma = True
            print("¡La cerradura se trabó por insistir demasiado! Alarma activada.")
        else:
            if energia < 40:
                print("Riesgo de alarma alto.")
                n_str = input("Elija un número de la suerte (1-3): ")
                while not n_str.isdigit() or int(n_str) < 1 or int(n_str) > 3:
                    n_str = input("Error. Elija entre 1 y 3: ")
                
                if n_str == "3":
                    alarma = True
                    print("¡Activaste los sensores! Alarma encendida.")

            if not alarma:
                cerraduras_abiertas = cerraduras_abiertas + 1
                print("¡Cerradura abierta con éxito!")

    elif opcion == "2":
        racha_forzar = 0 
        energia = energia - 10
        tiempo = tiempo - 3
        
        print("Iniciando hackeo...")
        for i in range(1, 5):
            codigo_parcial = codigo_parcial + "A"
            print(f"Progreso: {i*25}%... Código: {codigo_parcial}")
            
        if len(codigo_parcial) >= 8:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas = cerraduras_abiertas + 1
                codigo_parcial = ""
                print("¡Panel hackeado! Una cerradura se abrió.")

   
    elif opcion == "3":
        racha_forzar = 0 
        tiempo = tiempo - 1
        recuperacion = 15
        
        if alarma:
            print("Descansar con alarma es difícil. Pierdes energía extra.")
            energia = energia - 10
            
        energia = energia + recuperacion
        if energia > 100:
            energia = 100
        print(f"Has descansado. Energía actual: {energia}")

    else:
        print("Opción no válida.")

print("\n=== FIN DE LA MISIÓN ===")
if cerraduras_abiertas == 3:
    print(f"¡VICTORIA! El Agente {nombre_agente} ha abierto la bóveda.")
elif energia <= 0 or tiempo <= 0:
    print("DERROTA. Te has quedado sin recursos.")
else:
    print("DERROTA. El sistema se bloqueó permanentemente.")

print("--- BIENVENIDO A LA ARENA ---")
nombre = input("Nombre del Gladiador: ")

while nombre == "" or not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

vida_gladiador = 100
vida_enemigo = 100
pociones = 3
danio_pesado_base = 15
danio_enemigo = 12
juego_activo = True

print("\n=== INICIO DEL COMBATE ===")

while vida_gladiador > 0 and vida_enemigo > 0:
    print(f"\n{nombre} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
    
    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")
    
    opcion = input("Opción: ")
    
    while not opcion.isdigit() or (opcion != "1" and opcion != "2" and opcion != "3"):
        print("Error: Ingrese un número válido (1, 2 o 3).")
        opcion = input("Opción: ")
    
    if opcion == "1":
        if vida_enemigo < 20:
            danio_final = danio_pesado_base * 1.5
            print("¡GOLPE CRÍTICO!")
        else:
            danio_final = float(danio_pesado_base)
            
        vida_enemigo = vida_enemigo - danio_final
        print(f"¡Atacaste al enemigo por {danio_final} puntos de daño!")

    elif opcion == "2":
        print(">> ¡Inicias una ráfaga de golpes!")
        for i in range(3):
            vida_enemigo = vida_enemigo - 5
            print("> Golpe conectado por 5 de daño")

    elif opcion == "3":
        if pociones > 0:
            vida_gladiador = vida_gladiador + 30
            if vida_gladiador > 100:
                vida_gladiador = 100
            pociones = pociones - 1
            print(f"Te has curado. Vida actual: {vida_gladiador}. Pociones restantes: {pociones}")
        else:
            print("¡No quedan pociones! Pierdes el turno.")

    if vida_enemigo > 0:
        vida_gladiador = vida_gladiador - danio_enemigo
        print(f">> ¡El enemigo te atacó por {danio_enemigo} puntos de daño!")

print("\n=== FIN DEL COMBATE ===")
if vida_gladiador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")