import math

minutosUser = int(input("tempo em minutos: "))
hora = 60
horaArrendondada = math.floor(minutosUser / hora)

minutos = minutosUser - 1 * hora
if minutos == 60:
    horaArrendondada + 1
    minutos = 0

print(f"Duração: {horaArrendondada} e {minutos} minutos.")
