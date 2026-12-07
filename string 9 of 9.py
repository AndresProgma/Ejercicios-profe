class Strings:
    """
    Clase con métodos para manipulación y operaciones con cadenas de texto.
    Incluye funciones para manipular, validar y transformar strings.
    """
    
    def es_palindromo(texto):
        texto_invertido=texto[::-1]
        if texto_invertido == texto and texto==texto_invertido:
            return True
        else:
            return False
        """
        Verifica si una cadena es un palíndromo (se lee igual de izquierda a derecha y viceversa).
        
        Args:
            texto (str): Cadena a verificar
            
        Returns:
            bool: True si es palíndromo, False en caso contrario
        """
        
    
    def invertir_cadena(texto):
        nueva_palabra=""
        for palabra in range(len(texto)-1,-1,-1):
            nueva_palabra=nueva_palabra+texto[palabra]
        print(nueva_palabra)

        """
        Invierte una cadena de texto sin usar slicing ni reversed().
        
        Args:
            texto (str): Cadena a invertir
            
        Returns:
            str: Cadena invertida
        """
        
    
    def contar_vocales(texto):
        suma=0
        vocales=["a","e","i","o","u"]
        for i in range(len(texto)):
            if texto[i] in vocales:
                suma=suma+1
        print(suma)
        """
        Cuenta el número de vocales en una cadena.
        
        Args:
            texto (str): Cadena para contar vocales
            
        Returns:
            int: Número de vocales en la cadena
        """
        
    
    def contar_consonantes(texto):
        suma=0
        consonantes=["b", "c", "d", "f", "g", "h", "j", "k", "l","m", "n", "ñ", "p", "q", "r", "s", "t", "v", "w", "x", "y", "z"]
        for i in range(len(texto)):
            if texto[i] in consonantes:
                suma=suma+1
        
        print(suma)
        """
        Cuenta el número de consonantes en una cadena.
        
        Args:
            texto (str): Cadena para contar consonantes
            
        Returns:
            int: Número de consonantes en la cadena
        """
        
    
    def es_anagrama(texto1, texto2):
        suma=0
        for i in range(len(texto1)):
            if texto1[i] not in texto2:
                return False
        return True


        """
        Verifica si dos cadenas son anagramas (contienen exactamente los mismos caracteres).
        
        Args:
            texto1 (str): Primera cadena
            texto2 (str): Segunda cadena
            
        Returns:
            bool: True si son anagramas, False en caso contrario
        """
        
    
    def contar_palabras(texto):
        suma=1
        
        if texto[0]==" "and len(texto)>0:
            suma=suma-1

        for i in range(len(texto)-1):
            
            if texto[i]== " " and texto[i+1] !=" ":
                suma=suma+1
        print(suma)
        

        """
        Cuenta el número de palabras en una cadena.
        
        Args:
            texto (str): Cadena para contar palabras
            
        Returns:
            int: Número de palabras en la cadena
        """
        
    
    def palabras_mayus(texto):
        nueva=""
        if len(texto)==0:
            return 0
        
        if texto[0]==" ":
            nueva= nueva+texto[0]
        else:
            nueva=nueva+texto[0].upper()

        for i in range(1,len(texto)-1):
            
            if texto[i-1]== " " and texto[i] !=" ":
                nueva=nueva+texto[i].upper()
            else:
                nueva=nueva+texto[i]
        
            
        print(nueva)
        
        """
        Pon en Mayuscula la primera letra de cada palabra en una cadena.
        
        Args:
            texto (str): Cadena
            
        Returns:
            str: Cadena con la primera letra de cada palabra en mayúscula
        """
        
    
    def eliminar_espacios_duplicados(texto):

        texto_nuevo=" ".join(texto.split())
            
        print(texto_nuevo)


        """
        Elimina espacios duplicados en una cadena.
        
        Args:
            texto (str): Cadena con posibles espacios duplicados
            
        Returns:
            str: Cadena sin espacios duplicados
        """
        
    
    def es_numero_entero(texto):


        for i in range(len(texto)):
            if i==0 and texto[i] in "+-":
                if len(texto)==1:
                    return False
                return False
            elif texto[i] not in "0123456789":
                return False

        return True

        """
        Verifica si una cadena representa un número entero sin usar isdigit().
        
        Args:
            texto (str): Cadena a verificar
            
        Returns:
            bool: True si la cadena representa un número entero, False en caso contrario
        """
        
    
    def cifrar_cesar(texto, desplazamiento):
        letra_nueva=""
        alfabeto = "abcdefghijklmnopqrstuvwxyz"
        for i in texto:
            posicion_letra_antigua=alfabeto.find(i)

            letra_nueva=letra_nueva+alfabeto[posicion_letra_antigua+desplazamiento]
        print(letra_nueva)


        """
        Aplica el cifrado César a una cadena de texto.
        
        Args:
            texto (str): Cadena a cifrar
            desplazamiento (int): Número de posiciones a desplazar cada letra
            
        Returns:
            str: Cadena cifrada
        """
        
    
    def descifrar_cesar(texto, desplazamiento):
        letra_descifrada=""
        alfabeto = "abcdefghijklmnopqrstuvwxyz"
        for i in texto:
            posicion_letra_antigua=alfabeto.find(i)
        
            letra_descifrada=letra_descifrada+alfabeto[posicion_letra_antigua-desplazamiento]
        print(letra_descifrada)



        """
        Descifra una cadena cifrada con el método César.
        
        Args:
            texto (str): Cadena cifrada
            desplazamiento (int): Número de posiciones que se desplazó cada letra
            
        Returns:
            str: Cadena descifrada
        """
        
    
    def encontrar_subcadena( texto, subcadena):
        posicion=[]
        
        for i in range(len(texto)-len(subcadena)+1):
            coincidencia=0
            for j in range(len(subcadena)):
                
                if texto[i+j]==subcadena[j]:
                    coincidencia=coincidencia+1

            if coincidencia==len(subcadena):
                posicion.append(i)


        print(posicion)









        """
        Encuentra todas las posiciones de una subcadena en un texto sin usar find() o index().
        
        Args:
            texto (str): Cadena principal
            subcadena (str): Subcadena a buscar
            
        Returns:
            list: Lista con las posiciones iniciales de cada ocurrencia
        """

    bool=es_palindromo("reconocer") 
    print(bool) 

    invertir_cadena("hola")
    contar_vocales("hola jeje")
    contar_consonantes("hola como estas tu")
    xd=es_anagrama("amores","roma")
    print(xd)
    contar_palabras("hola como estas estoy utikizando una forma diferente de encontrar palabras")
    palabras_mayus(" hola como estas estoy utikizando una forma diferente de encontrar palabras")




    eliminar_espacios_duplicados("jejejeje     hola   que  mas")
    cifrar_cesar("hola",2)
    descifrar_cesar("jqnc",2)
    encontrar_subcadena(" hola mi vida, como estas mi vida vida","vida")