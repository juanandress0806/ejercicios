#---- Ejercicio 1 ----

artistas = ["Romeo Santos","Anuel","Diomedez Diaz","kris R","Geezydee","Amilcar Boscan"]

print(artistas[1],artistas[-1])

artistas[2] = "Luis Alberto Posada"
artistas.append("Yeison Jimenez")

print(artistas)
print(len(artistas))

#---- Ejercicio 2 ----
print("\n================================")
juegos = ["Free Fire","Dream League","Clash Royale","Red Dead Redemption II","Far Cry 6"]
precios = [150000,250000,100000,170000,110000]

print(juegos[2],precios[2])

precios[2] = 95000
juegos.append("Uncharted 4")
precios.append(120000)
subtotal = (precios[3] * 2) + precios[4]

print("videojuegos disponibles:",juegos,len(juegos))
print("valor de la compra:",subtotal)

#---- Ejercicio 3 ----
print("\n================================")
equipos = ["Real Madrid","Barcelona","Atletico de Madrid","Sevilla"]
puntos = [12,9,3,0]
print(equipos[0],puntos[0])

puntos[1] = puntos[1] + 3
equipos.append("Deportivo Cali")
puntos.append(12)
df = puntos[0] - puntos[1]
print("diferencia de puntos entre el primer y segundo equipo",df)

print(equipos,puntos)
print("cantidad de equipos:",len(equipos))

