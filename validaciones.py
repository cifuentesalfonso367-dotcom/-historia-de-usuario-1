def validar(data):
    datos=input(data)
    while not datos.isnumeric() or int(datos)<=0:
        print("error no se pueden numeros negativos o numero -> 0")
        datos=input(data)
    return int(datos)
    