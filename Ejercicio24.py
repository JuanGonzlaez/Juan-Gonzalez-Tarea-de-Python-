prestamo = float(input("Monto del préstamo: "))

interes_anual = prestamo * 0.05
interes_trimestre = interes_anual / 4
interes_mes = interes_anual / 12

total_intereses = interes_anual * 5  # 5 años
total_pagar = prestamo + total_intereses

print("Intereses en un año:", interes_anual)
print("Intereses en el tercer trimestre:", interes_trimestre)
print("Intereses en el primer mes:", interes_mes)
print("Total a pagar con intereses:", total_pagar)
