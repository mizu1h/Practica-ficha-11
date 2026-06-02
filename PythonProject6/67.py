from time import process_time_ns


def principal():
    m = open("archivo.txt")
    texto = m.read()
    cvoc = aculet = cpal= 0
    for car in texto:
        if car != " " and car != ".":
            aculet += 1
            if es_vocal(car):
                cvoc += 1
        else:
            cpal+=1
    porcentaje = calcular_procentaje(cvoc, aculet)
    promedio= calcular_promedio(aculet, cpal)
    print("Porcentaje de vocales sobre letras: ", porcentaje, "%")
    print("Promedio de letras por palabra: ", promedio)
    print("")
    print("")


def es_vocal(car):
    R=False
    if car in "aeiouAEIOU":
        R=True
    #return car in "aeiouAEIOU"(solo con este return hace lo mismo)
    return R

def calcular_procentaje(subtotal, total):
    porc=0
    if total>0:
        porc =subtotal * 100/total
    return porc

def calcular_promedio(acum,total):
    prom=0
    if total>0:
        prom=acum/total
    return prom


principal()