# 1. Preparación de variables
cuenta_total = 0
seguir = "si"

# 2. El bucle de compras
while seguir == "si":
    monto_prenda = float(input("¿Cuál es el precio de la prenda?: "))
    cuenta_total = cuenta_total + monto_prenda 
    seguir = input("¿Quieres seguir comprando? (si/no): ")

# 3. Lógica de descuento (FUERA del while, nota que no hay espacios al inicio)
if cuenta_total > 100:
    descuento = cuenta_total * 0.10
    pago_final = cuenta_total - descuento
    print("¡Felicidades! Se aplicó un descuento por compra mayor a 100.")
else:
    pago_final = cuenta_total
    print("No alcanzaste el descuento, sigue comprando la próxima.")

# 4. Resultado final
print("El monto total a pagar es:", pago_final)