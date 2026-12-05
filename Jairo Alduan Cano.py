

monitoreo = True


nivel = 10

while monitoreo:
if nivel == 0 or nivel == 100:

print("ERROR: Falla de lectura")

monitoreo = False

elif nivel < 15:

print("Control: Bomba encendida")

nivel += 5

elif nivel >= 15 and nivel <= 85:

print("Control: Normal")

nivel += 2

else:

print("Control: Bomba apagada")

nivel -= 4
