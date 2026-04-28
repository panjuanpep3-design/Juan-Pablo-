def mostrar_cartelera(peliculas):
    print("\nCARTELERA DISPONIBLE")
    i = 0
    while i < len(peliculas):
        print(str(i + 1) + ". " + peliculas[i]["titulo"] + " - $" + str(peliculas[i]["precio"]))
        i = i + 1
def procesar_compra():
    cartelera = [
        {"titulo": "Avengers", "precio": 12000},
        {"titulo": "Super Mario", "precio": 10000},
        {"titulo": "Inception", "precio": 15000}
    ]
    categorias = ["General", "Preferencial", "VIP"]

    mostrar_cartelera(cartelera)

    opcion = int(input("\nSelecciona el número de la película: ")) - 1

    if opcion < 0 or opcion >= len(cartelera):
        print("Esa película no existe.")
        return

    pelicula = cartelera[opcion]

    cantidad = int(input("¿Cuántas boletas quieres?: "))

    if cantidad <= 0:
        print("Debes comprar al menos una boleta.")
        return

    total = pelicula["precio"] * cantidad
  
    print("RESUMEN DE TU COMPRA")
    print("Película:", pelicula["titulo"])
    print("Cantidad:", cantidad)
    print("Total a pagar: $", total)
    print("Categoría:", categorias[0])
    print("¡Disfruta la función!")

procesar_compra()