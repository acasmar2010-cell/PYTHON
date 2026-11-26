#4.El bucle exterior controla cuántas letras se muestran en cada fila, y el bucle interior imprime una por una desde el principio de la palabra hasta esa posición.



palabra = input("Escribe una palabra: ")

for i in range (1, len(palabra),0 ,-1):
    for j in range(i):
        print (palabra[j] , end="")
    print () 
   