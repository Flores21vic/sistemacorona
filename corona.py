print("Corona circular")


radio_ma = float(input("Ingrese el radio mayor: "))
radio_me = float(input("Ingrese el radio menor: "))


area = 3.1416 * (radio_ma**2 - radio_me**2)
perimetro = 2 * 3.1416 * (radio_ma + radio_me)


print("Resultados")
print("Área:", round(area, 2))
print("Perímetro:", round(perimetro, 2))
