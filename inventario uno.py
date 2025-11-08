
#ingrese nombre del producto
nombre=input("ingrese nombre de producto-->")

precio=input("ingrese precio de producto-->")

#condicional while si ingresa numeros termina el bucle de lo contrario continua
while not precio .isnumeric():

    print("ingrese solo numeros")

    precio=input("ingrese precio->")

#convertir precio
precioconvertido=float(precio)

#ingresa cantidad del producto
cantidad=input("ingrese cantidad-->")

#condicional while si ingresa numeros termina el bucle de lo contrario continua
while not cantidad.isnumeric():
    
    print("ingrese solo numeros")

    cantidad=input("ingresecantidad->")

#convertir
cantidadconvertida=int(cantidad)

#operacion para el total
costototal=int(precioconvertido*cantidadconvertida)

#mostrar
print(f"producto: {nombre} | precio: {precio} | cantidad {cantidad} | total: {costototal}")





