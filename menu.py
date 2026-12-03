MENU = [
["Empanadas de añejo", "entradas", 10000,],
["Bandeja paisa", "plato fuerte", 40000,],
["Postre de tres leches", "postres", 12000,],
["Cuy asado", "plato fuerte", 70000,],
["Limonada", "Bebidas", 5000,],
["Ensalada de frutas", "entradas", 12000,],
["Hornado pastuso", "plato tradicional",20000,],
]
Categoria_objetivo = input("Ingrese la categoria objetivo:")
Umbral_precio = float(input("Ingrese el umbral de precio base:"))

def calcular_precio_final(producto, Categoria_objetivo, Umbral_precio):
    categoria=producto[1]
    precio_base=producto[2]
    
    if categoria == Categoria_objetivo and precio_base > Umbral_precio:
        return precio_base *0.85
    return precio_base

for producto in MENU:
      nombre=producto[0]
      categoria=producto[1]
      precio_base=producto[2]
      precio_final=calcular_precio_final(producto, Categoria_objetivo, Umbral_precio)
      
      print(
            f" producto: {nombre} | categoria: {categoria} |"
            f"precio base: {precio_base} | precio final:{precio_final} "
           )
