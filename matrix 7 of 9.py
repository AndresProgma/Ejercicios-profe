class Matrix:
    """
    Clase con métodos para operaciones sobre matrices.
    Incluye operaciones aritméticas, propiedades y transformaciones matriciales.
    """

    def suma_matrices( A, B):
        c=[[None,None],[None,None]]
        for i in range(len(A)):
            
            for j in range(len(B)):
                c[i][j]=A[i][j]+B[i][j]

        print(c)




        """
        Suma dos matrices elemento a elemento.

        Args:
            A (list): Primera matriz (lista de listas)
            B (list): Segunda matriz (lista de listas), debe tener las mismas dimensiones que A

        Returns:
            list: Matriz resultante de la suma

        Raises:
            ValueError: Si las matrices tienen dimensiones incompatibles

        Ejemplo:
            suma_matrices([[1, 2], [3, 4]], [[5, 6], [7, 8]]) -> [[6, 8], [10, 12]]
        """
        

    def resta_matrices(self, A, B):
        c=[[None,None],[None,None]]
        for i in range(len(A)):
                    
            for j in range(len(B)):
                c[i][j]=A[i][j]-B[i][j]
        
                print(c)
        """

        Resta dos matrices elemento a elemento (A - B).

        Args:
            A (list): Primera matriz (lista de listas)
            B (list): Segunda matriz (lista de listas), debe tener las mismas dimensiones que A

        Returns:
            list: Matriz resultante de la resta

        Raises:
            ValueError: Si las matrices tienen dimensiones incompatibles

        Ejemplo:
            resta_matrices([[5, 6], [7, 8]], [[1, 2], [3, 4]]) -> [[4, 4], [4, 4]]
        """
        

    def multiplicar_matrices(A, B):
        filas_A = len(A)
        columnas_A = len(A[0])
        columnas_B = len(B[0])

        # Crear la matriz C con ceros de tamaño (filas_A x columnas_B)
        C = [[0 for _ in range(columnas_B)] for _ in range(filas_A)]

        for i in range(filas_A):
            for j in range(columnas_B):
                suma = 0
                for k in range(columnas_A):  # o len(B), que es igual
                    suma += A[i][k] * B[k][j]
                C[i][j] = suma

        return C

        """
        Multiplica dos matrices usando la multiplicación matricial estándar.
        El número de columnas de A debe ser igual al número de filas de B.

        Args:
            A (list): Primera matriz de dimensiones m x n
            B (list): Segunda matriz de dimensiones n x p

        Returns:
            list: Matriz resultante de dimensiones m x p

        Raises:
            ValueError: Si las dimensiones son incompatibles para multiplicación

        Ejemplo:
            multiplicar_matrices([[1, 2], [3, 4]], [[5, 6], [7, 8]]) -> [[19, 22], [43, 50]]
        """
        

    def multiplicar_escalar(matriz, escalar):
        filas_matriz=len(matriz)
        columnas_matriz=len(matriz[0])

        C=[[0 for _ in range(columnas_matriz)] for _ in range(filas_matriz)]

        for i in range(filas_matriz):

            for j in range(columnas_matriz):      
                    C[i][j]=matriz[i][j]*escalar

        print(C)
            





        """
        Multiplica cada elemento de la matriz por un escalar.

        Args:
            matriz (list): Matriz (lista de listas)
            escalar (number): Valor escalar por el que se multiplica

        Returns:
            list: Matriz con cada elemento multiplicado por el escalar

        Ejemplo:
            multiplicar_escalar([[1, 2], [3, 4]], 3) -> [[3, 6], [9, 12]]
        """
        

    def transpuesta(matriz):
        filas_matriz=len(matriz)
        columnas_matriz=len(matriz[0])
        
        C=[[0 for _ in range(filas_matriz)] for _ in range(columnas_matriz)]

        for i in range(columnas_matriz):

            for j in range(filas_matriz):
                C[i][j]=matriz[j][i]

        print(C)
        """
        Calcula la transpuesta de una matriz (intercambia filas por columnas).

        Args:
            matriz (list): Matriz (lista de listas)

        Returns:
            list: Matriz transpuesta

        Ejemplo:
            transpuesta([[1, 2, 3], [4, 5, 6]]) -> [[1, 4], [2, 5], [3, 6]]
        """
        

    def es_cuadrada(matriz):
        filas_matriz=len(matriz)
        columnas_matriz=len(matriz[0])
        if filas_matriz == columnas_matriz:
            return True
        else:
            return False


        

        
        """
        Verifica si una matriz es cuadrada (mismo número de filas y columnas).

        Args:
            matriz (list): Matriz (lista de listas)

        Returns:
            bool: True si la matriz es cuadrada, False en caso contrario

        Ejemplo:
            es_cuadrada([[1, 2], [3, 4]]) -> True
            es_cuadrada([[1, 2, 3], [4, 5, 6]]) -> False
        """
        

    def es_simetrica(matriz):
        filas_matriz=len(matriz)
        columnas_matriz=len(matriz[0])
        
        for i in range(filas_matriz):
            

            for j in range(i+1,columnas_matriz):

                a=matriz[i][j]
                b=matriz[j][i]

                print(a)
                print(b)

                if a==b and b==a:
                    print("iguales")
                else:
                    return False

        return True
        
        """
        Verifica si una matriz es simétrica (igual a su transpuesta).
        Solo aplica a matrices cuadradas.

        Args:
            matriz (list): Matriz cuadrada (lista de listas)

        Returns:
            bool: True si la matriz es simétrica, False en caso contrario

        Ejemplo:
            es_simetrica
            ([[1, 2, 3], 
              [2, 5, 6], 
              [3, 6, 9]]) -> True
            es_simetrica([[1, 2], [3, 4]]) -> False
        """
        

    def traza(matriz):
        filas_matriz=len(matriz)
        columnas_matriz=len(matriz[0])
        suma=0
        for i in range(filas_matriz):
            
            suma=suma+matriz[i][i]
            
        print(suma)
                
        """
        Calcula la traza de una matriz cuadrada (suma de los elementos de la diagonal principal).

        Args:
            matriz (list): Matriz cuadrada (lista de listas)

        Returns:
            number: La suma de los elementos de la diagonal principal

        Raises:
            ValueError: Si la matriz no es cuadrada

        Ejemplo:
            traza([[1, 2], [3, 4]]) -> 5
            traza([[1, 0, 0], [0, 5, 0], [0, 0, 9]]) -> 15
        """
        

    def determinante_2x2(matriz):
        filas_matriz=len(matriz)
        columnas_matriz=len(matriz[0])
        
        multi=1
        for i in range(filas_matriz):
            multi=multi*matriz[i][i]
            
        
        
        multi2=1
        k=0
        for j in range(columnas_matriz-1,-1,-1):
            
            multi2=multi2*matriz[k][j]
            k=k+1
            
        
       
        determinante=multi-multi2

        print(determinante)

        #esta solucion se puede hacer solo con los indices 


        """
        Calcula el determinante de una matriz 2x2.
        det([[a, b], [c, d]]) = a*d - b*c

        Args:
            matriz (list): Matriz 2x2 (lista de listas)

        Returns:
            number: El determinante de la matriz

        Raises:
            ValueError: Si la matriz no es 2x2

        Ejemplo:
            determinante_2x2([[3, 8], [4, 6]]) -> -14
            determinante_2x2([[1, 2], [3, 4]]) -> -2
        """
        

    def determinante_3x3(matriz):
        
        determinante_a=matriz[0][0]*((matriz[1][1]*matriz[2][2])-((matriz[2][1]*matriz[1][2])))
        determinante_b=(-matriz[0][1])*((matriz[1][0]*matriz[2][2])-((matriz[2][0]*matriz[1][2])))
        determinante_c=matriz[0][2]*((matriz[1][0]*matriz[2][1])-((matriz[2][0]*matriz[1][1])))
        

        suma=determinante_a+determinante_b+determinante_c
        print(suma)
        """
        Calcula el determinante de una matriz 3x3 usando la regla de Sarrus.

        Args:
            matriz (list): Matriz 3x3 (lista de listas)

        Returns:
            number: El determinante de la matriz

        Raises:
            ValueError: Si la matriz no es 3x3

        Ejemplo:
            determinante_3x3([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) -> 0
            determinante_3x3([[1, 0, 0], [0, 2, 0], [0, 0, 3]]) -> 6
        """
        

    def identidad(n):
        
        C=[[ 0 for _ in range(n) ]for _ in range(n)]
     

        for j in range(n):
            C[j][j]=1

        print(C)

        """
        Genera una matriz identidad de tamaño n x n.
        La diagonal principal tiene 1s y el resto 0s.

        Args:
            n (int): Tamaño de la matriz identidad

        Returns:
            list: Matriz identidad n x n

        Ejemplo:
            identidad(2) -> [[1, 0], [0, 1]]
            identidad(3) -> [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
        """
        

    def diagonal(matriz):
        columnas_matriz=len(matriz[0])
        C=[0 for _ in range(columnas_matriz)]

        for i in range(columnas_matriz):
            C[i]=matriz[i][i]

        print(C)




        """
        Extrae los elementos de la diagonal principal de una matriz cuadrada.

        Args:
            matriz (list): Matriz cuadrada (lista de listas)

        Returns:
            list: Lista con los elementos de la diagonal principal

        Raises:
            ValueError: Si la matriz no es cuadrada

        Ejemplo:
            diagonal([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) -> [1, 5, 9]
            diagonal([[3, 0], [0, 7]]) -> [3, 7]
        """
        

    def es_diagonal(matriz):
        filas_matriz=len(matriz)
        columnas_matriz=len(matriz[0])
        c=0
        for i in range(filas_matriz):
                    
        
            for j in range(i+1,columnas_matriz):
        
                a=matriz[i][j]
                b=matriz[j][i]
        
                
        
                if (a!=0 or b!=0):
                    return False

        return True
                
        """
        Verifica si una matriz cuadrada es diagonal
        (todos los elementos fuera de la diagonal principal son cero).

        Args:
            matriz (list): Matriz cuadrada (lista de listas)

        Returns:
            bool: True si la matriz es diagonal, False en caso contrario

        Ejemplo:
            es_diagonal([[3, 0], [0, 7]]) -> True
            es_diagonal([[1, 2], [0, 4]]) -> False
        """
        

    def rotar_90(matriz):
        filas_matriz=len(matriz)
        columnas_matriz=len(matriz[0])

        C=[[0 for _ in range(columnas_matriz)]for _ in range(columnas_matriz)]
        
        for i in range(filas_matriz):
            k=columnas_matriz-1
            for j in range(columnas_matriz):
                C[i][j]=matriz[k][i]
                k=k-1
        print(C)

        """
        Rota una matriz 90 grados en sentido horario.

        Args:
            matriz (list): Matriz (lista de listas)

        Returns:
            list: Matriz rotada 90 grados en sentido horario

        Ejemplo:
            rotar_90([[1, 2], [3, 4]]) -> [[3, 1], [4, 2]]
            rotar_90([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) -> [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
        """
        

    def buscar_en_matriz(matriz, valor):
        filas_matriz=len(matriz)
        columnas_matriz=len(matriz[0])
        lista_total=[]



        for i in range(filas_matriz):
            lista=[]
            for j in range(columnas_matriz):
                buscado=matriz[i][j]
                if valor ==buscado:
                    lista.append(i)
                    lista.append(j)
            lista_total.append(lista)

        print(lista_total)
            


                    



        """
        Busca un valor en la matriz y retorna todas las posiciones donde se encuentra.

        Args:
            matriz (list): Matriz (lista de listas)
            valor: Valor a buscar en la matriz

        Returns:
            list: Lista de tuplas (fila, columna) con las posiciones del valor.
                  Retorna lista vacía si no se encuentra.

        Ejemplo:
            buscar_en_matriz([[1, 2, 3], [4, 2, 6], [7, 8, 2]], 2) -> [(0, 1), (1, 1), (2, 2)]
            buscar_en_matriz([[1, 2], [3, 4]], 9) -> []
        """
    
    """diagonal([[3, 8,3,3], 
              [4, 6,3,6],
              [1,2,3,4],
              [5,6,7,8]])"""
    #identidad(3)
    #rotar_90([[1, 2, 3], [4, 5, 6], [7, 8, 9]])


    buscar_en_matriz([[1, 2, 3], [4, 2, 6], [7, 8, 2]], 2)
    """es_simetrica
                ([[1, 2, 3], 
                  [2, 5, 6], 
                  [3, 6, 9]]) -> True"""