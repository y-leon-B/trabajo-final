#==================================================================

# INTEGRANGTES DE GRUPO:
# Angello Salazar Vasco
# Yimmy Becerra Leon

#===================================================================

# Definicion de la funcion con parametros

def calcular_descuento(precio_original, porcentaje_descuento):
    valor_descuento = precio_original * (porcentaje_descuento / 100)
    valor_final = precio_original - valor_descuento

 # Mostrar resultados en pantalla utilizando print

    print(f"valor descontado: ${valor_descuento:.2f}")
    print(f"valor final: ${valor_final:.2f}")

    if valor_final > 100000:
      print("el precio final supera los 100000")
    else:
      print("el precio final no supera los 100000")

#Bloque principal para pedir datos

#Pedir datos con input al usuario

precio_original = float(input("ingrese el precio del producto: "))
porcentaje_descuento = float(input("ingrese el porcentaje de descuento: "))  

calcular_descuento(precio_original,porcentaje_descuento)