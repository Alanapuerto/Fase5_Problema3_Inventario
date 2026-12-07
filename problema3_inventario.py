# PROBLEMA 3: SISTEMA DE REABASTECIMIENTO DE INVENTARIO

# Matriz con la información de los artículos
# [Código, Nombre, Stock actual, Stock mínimo]

inventario = [
    ["A001", "Arroz", 8, 20],
    ["A002", "Azucar", 25, 15],
    ["A003", "Aceite", 4, 12],
    ["A004", "Cafe", 10, 10],
    ["A005", "Leche", 3, 18]
]


# Funcion para calcular la cantidad que se debe pedir
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Programa principal
print("========================================")
print("     SISTEMA DE REABASTECIMIENTO")
print("========================================")

print("\nINFORME DE INVENTARIO")
print("----------------------------------------")

# Recorrer la matriz y calcular el reabastecimiento
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print("\nArticulo:", nombre)
    print("Codigo:", codigo)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad)

print("\n========================================")
print("       FIN DEL INFORME")
print("========================================")