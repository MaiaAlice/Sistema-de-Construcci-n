from datos import MATERIALES, PRECIOS

def calcular(tipo, metros):
    materiales = MATERIALES[tipo]
    resultado = {}
    costo_total = 0

    for mat, cantidad in materiales.items():
        total_mat = cantidad * metros
        costo = total_mat * PRECIOS[mat]
        resultado[mat] = (total_mat, costo)
        costo_total += costo

    return resultado, costo_total