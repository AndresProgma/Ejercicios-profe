import math


class Stats:
    def promedio(numeros):
        suma=0
        for i in range(len(numeros)):
            suma=suma+numeros[i]
        print(suma/len(numeros))


        """
        Calcula la media aritmética de una lista de números.
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            float: La media aritmética de los números
            
        Ejemplo:
            promedio([1, 2, 3, 4, 5]) -> 3.0
        """
        
    
    def mediana(numeros):

        numero1=len(numeros)//2

        for i in range(len(numeros)):

            for i in range(0,len(numeros)-1):
                if numeros[i]>numeros[i+1]:
                    numeros[i+1],numeros[i]=numeros[i],numeros[i+1]

        print (numeros)
        print(type(numero1))
        mediana=0
        if len(numeros) % 2 !=0:
            mediana=numeros[numero1]
        else:
            mediana=(numeros[int(numero1)]+numeros[int(numero1-1)])//2
        print(mediana)

        """
        Encuentra el valor mediano de una lista de números.
        Para listas con número par de elementos, retorna el promedio de los dos valores centrales.
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            float: El valor mediano
            
        Ejemplo:
            mediana([1, 2, 3, 4, 5]) -> 3.0
            mediana([1, 2, 3, 4]) -> 2.5
        """
        
    
    def moda(numeros):
        
        lista_frecuencia=[]
        vistos=[]
        for i in range(len(numeros)):
            frecuencia=0
            if numeros[i] not in vistos:
                vistos.append(numeros[i])
            
                for j in range(len(numeros)):
                    if numeros[i]==numeros[j]:
                        frecuencia=frecuencia+1
            
                lista_frecuencia.append([numeros[i],frecuencia])
                


        #print(lista_frecuencia)
        mayor=0
        moda_valor=0
        for h in range(len(lista_frecuencia)):
            if lista_frecuencia[h][1]>mayor:
                mayor=lista_frecuencia[h][1]
                moda_valor=lista_frecuencia[h][0]

        print(mayor)
        print(moda_valor)




        """
        Encuentra el valor que aparece con mayor frecuencia en la lista.
        Si hay empate, retorna el primer valor encontrado.
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            number: El valor más frecuente
            
        Ejemplo:
            moda([1, 2, 2, 3, 3, 3]) -> 3
        """
        
    
    def desviacion_estandar(numeros):
        N=len(numeros)
        u=0
        xi_u=[]
        for i in range(N):
            u=u+numeros[i]

        
        suma_cuadrados=0
        for j in range(N):
            xi_u.append((numeros[j]-(u/N))**2)
            suma_cuadrados=suma_cuadrados+(numeros[j]-u/N)**2
        print(xi_u)
        print(math.sqrt(suma_cuadrados/N))


        """
        Calcula la desviación estándar de una lista de números.
        Usa la fórmula de desviación estándar poblacional.
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            float: La desviación estándar
            
        Ejemplo:
            desviacion_estandar([1, 2, 3, 4, 5]) -> 1.41...
        """
        
    
    def varianza(numeros):
        N=len(numeros)
        u=0
        xi_u=[]
        for i in range(N):
            u=u+numeros[i]
        
                
        suma_cuadrados=0
        for j in range(N):
            xi_u.append((numeros[j]-(u/N))**2)
            suma_cuadrados=suma_cuadrados+(numeros[j]-u/N)**2
        print(xi_u)
        print(suma_cuadrados/N)

        """
        Calcula la varianza de una lista de números.
        La varianza es el cuadrado de la desviación estándar.
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            float: La varianza
            
        Ejemplo:
            varianza([1, 2, 3, 4, 5]) -> 2.0
        """
        
    
    def rango(numeros):
        mayor=0
        menor=100000
        for i in range(len(numeros)):
            if numeros[i]>mayor:
                mayor=numeros[i]
            if numeros[i]<menor:
                menor=numeros[i]
        print(mayor-menor)


        """
        Calcula el rango (diferencia entre el valor máximo y mínimo).
        
        Args:
            numeros (list): Lista de números
            
        Returns:
            number: La diferencia entre max y min
            
        Ejemplo:
            rango([1, 5, 3, 9, 2]) -> 8
        """


    #promedio([1, 2, 3, 4, 5])
    #mediana([2, 1, 8, 5, 3, 7])
    #moda([1,1,3,4,5, 2, 2, 3,1, 3, 3])
    varianza([1, 2, 3, 4, 5])
    rango([1, 5, 3, 9, 2])