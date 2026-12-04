
pasajero = "Laura Gomez"
pesos = [12.5, 8.0]
pesos.append(4.5)
tarifa_kilo = 12000
equipaje_prioritario = True

print("--- INFORMACION DE VUELO ---")
print("Pasajera:", pasajero)
print("Cantidad de maletas:", len(pesos))
print("Primera maleta:", pesos[0], "kg")
print("Tarifa por kilogramo: $", tarifa_kilo)
print("Equipaje prioritario:", equipaje_prioritario)


peso_total_inicial = pesos[0] + pesos[1] + pesos[2]
print("\n--- DESAFIO 1 ---")
print("Peso total inicial de las tres maletas:", peso_total_inicial, "kg")

pesos[1] = pesos[1] - 2
print("\n--- DESAFIO 2 ---")
print("Nuevo valor de la segunda maleta (Indice 1):", pesos[1], "kg")

nuevo_peso_total = pesos[0] + pesos[1] + pesos[2]
valor_a_pagar = nuevo_peso_total * tarifa_kilo

print("\n--- DESAFIO 3 ---")
print("Nuevo peso total de las maletas:", nuevo_peso_total, "kg")
print("Valor total a pagar: $", valor_a_pagar)




mision = "ORION-7"
combustible = [120.0, 85.5]
combustible.append(64.5)
modulo_activo = True

print("--- INFORMACION DE LA MISION ---")
print("Mision:", mision)
print("Reservas:", combustible)
print("Modulos registrados:", len(combustible))
print("Combustible del modulo 2:", combustible[1])
print("Modulo activo:", modulo_activo)


combustible[2] = combustible[2] - 14.5
print("\n--- DESAFIO 1 ---")
print("Reserva restante actualizada:", combustible)

consumos = [12.0, 8.5, 14.5]
print("\n--- DESAFIO 2 ---")
print("Arreglo de consumos:", consumos)
print("Consumo del segundo modulo (indice 1):", consumos[1])

combustible_total = combustible[0] + combustible[1] + combustible[2]
print("\n--- DESAFIO 3 ---")
print("Combustible total restante de los tres modulos:", combustible_total)





vivienda = "Apartamento 302"
consumos = [42.5, 31.0]
consumos.append(18.5)
precio_kwh = 950
medidor_digital = True

print("--- INFORMACION DE CONSUMO ELECTRICO ---")
print("Vivienda:", vivienda)
print("Zonas registradas:", len(consumos))
print("Consumo zona 1:", consumos[0])
print("Precio por kwh: $", precio_kwh)
print("Medidor digital:", medidor_digital)

consumos[1] = consumos[1] + 6.0
print("\n--- DESAFIO 1 ---")
print("Nuevo consumo de la segunda zona (indice 1):", consumos[1], "kWh")

zonas = ["Sala", "Cocina", "Estudio"]
print("\n--- DESAFIO 2 ---")
print("Arreglo de zonas:", zonas)
print("Nombre de la tercera zona (indice 2):", zonas[2])

consumo_total_actualizado = consumos[0] + consumos[1] + consumos[2]
costo_total = consumo_total_actualizado * precio_kwh

print("\n--- DESAFIO 3 ---")
print("Consumo total actualizado:", consumo_total_actualizado, "kWh")
print("Costo total del consumo: $", costo_total)




estacion = "Bosque Norte"
temperaturas = [18.5, 20.0]
temperaturas.append(19.5)
unidad = "Celsius"
sensor_activo = True

print("--- INFORMACION DE SENSORES ---")
print("Estacion:", estacion)
print("Lecturas registradas:", len(temperaturas))
print("Primera lectura:", temperaturas[0])
print("Unidad:", unidad)
print("Sensor activo:", sensor_activo)

temperaturas[0] = temperaturas[0] - 1.5
print("\n--- DESAFiO 1 ---")
print("Valor corregido de la primera lectura (Indice 0):", temperaturas[0], "°C")

humedades = [65, 70, 68]
print("\n--- DESAFIO 2 ---")
print("Arreglo de humedades:", humedades)
print("Humedad del tercer punto (indice 2):", humedades[2], "%")

promedio_temperaturas = (temperaturas[0] + temperaturas[1] + temperaturas[2]) / len(temperaturas)
print("\n--- DESAFIO 3 ---")
print("Promedio de las tres temperaturas corregidas:", promedio_temperaturas, "°C")




museo = "Museo de la Ciencia"
capacidades = [35, 28]
capacidades.append(20)
entrada = 18000
visita_guiada = False

print("--- INFORMACION DEL MUSEO ---")
print("Museo:", museo)
print("Salas registradas:", len(capacidades))
print("Capacidad sala 2:", capacidades[1])
print("Valor entrada: $", entrada)
print("Visita guiada:", visita_guiada)


capacidades[1] = capacidades[1] + 7
print("\n--- DESAFIO 1 ---")
print("Nueva capacidad de la segunda sala (índice 1):", capacidades[1], "personas")

salas = ["Universo", "Océanos", "Inventos"]
salas.append("Robotica")
print("\n--- DESAFIO 2 ---")
print("Arreglo de salas:", salas)
print("Longitud del arreglo salas:", len(salas))

aforo_total = capacidades[0] + capacidades[1] + capacidades[2]
ingreso_posible = aforo_total * entrada

print("\n--- DESAFIO 3 ---")
print("Aforo total actualizado de las salas:", aforo_total, "personas")
print("Ingreso posible con cupo lleno: $", ingreso_posible)




ruta = "Ruta Centro"
distancias = [4.5, 7.0]
distancias.append(3.5)
costo_km = 2500
entrega_urgente = False

print("--- INFORMACION DE LA RUTA DE ENTREGAS ---")
print("Ruta:", ruta)
print("Numero de entregas:", len(distancias))
print("Primera distancia:", distancias[0], "km")
print("Costo por km: $", costo_km)
print("Entrega urgente:", entrega_urgente)


distancias[1] = distancias[1] + 2.0
print("\n--- DESAFIO 1 ---")
print("Nueva distancia de la segunda entrega (indice 1):", distancias[1], "km")

destinatarios = ["Sara", "Luis", "Diana"]
destinatarios[0] = "Camila"
print("\n--- DESAFIO 2 ---")
print("Lista de destinatarios actualizada:", destinatarios)

distancia_total_actualizada = distancias[0] + distancias[1] + distancias[2]
costo_total_ruta = distancia_total_actualizada * costo_km

print("\n--- DESAFIO 3 ---")
print("Distancia total actualizada:", distancia_total_actualizada, "km")
print("Costo total de la ruta: $", costo_total_ruta)




