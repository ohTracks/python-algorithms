import math

duracao = int(input("tempo em minutos: "))

hora = math.floor(duracao / 60)
minutos = duracao % 60


print(f"Duração: {hora} hora(s) e {minutos} minutos.")
