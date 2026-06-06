print("Bienvenido a tu asistente financiero, porfavor compate tu presupuesto")
presupuesto = float(input("Ingresa tu presupuesto: "))

print("Define tus gastos porfavor ")
transporte = float(input("Costo transporte: "))
comida = float(input("Costo comida: "))
material_escolar = float(input("Costo material: "))

gasto_total = float(transporte + comida + material_escolar)
print("Tu gasto total fue de: ", gasto_total)

presupuesto_final = presupuesto - gasto_total
print("Tu presupuesto final es de: ", presupuesto_final)

if presupuesto_final >= presupuesto * 0.2:
    print("Tienes suficiente saldo para tus gastos")
elif presupuesto_final == 0:
    print("Has agotado tu presupuesto completamente")
elif presupuesto_final < 0:
    print("Has excedido tu saldo disponible")
    print("Deberias revisar tus gastos y ajustarlos para no gastar mas de lo que tienes")
else:
    print("Ten cuidado , tu saldo esta por debajo del 20% de tu saldo disponible")