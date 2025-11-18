#1.listas
##Es una estructura de datos que deja que se guarden datos de cualquier tipo y es mutable
#Es mutable porque se puede cambiar su contenido sin necesidad de crear una nueva lista
#Necesito agregar y reordenar tareas
#Contar cuantas nuevas personas van llegando a la fiesta
##Ejemplo CRUD:
#Agregar usando .append() o insert()
nombres=["Ana", "Luis", "Pedro"]
#Si quiero agregar "maria",nombres.append("Maria")
#Read
#ver el primero: nombres [0],ver el ultimo [-1]
#UPDATE (Modificar)
# ¿Cómo?: Asignación directa por índice
# Si quiero cambiar "Luis" por "Luisa"...
# Primero: ¿En qué posición está Luis?
# Luego: nombres[posicion] = "Luisa"
# DELETE (Eliminar)
# ¿Cómo?: del, .remove() o .pop()
# Por índice: del nombres[1]
# Por valor: nombres.remove("Pedro")
# Último elemento: nombres.pop()

nombres=["Luisa", "Oscar", "Estiven"]

print("=== GESTIÓN DE NOMBRES ===")
print("1. Agregar un nombre")
print("2. Mostrar todos los nombres")
print("3. Cambiar un nombre")
print("4. Eliminar un nombre")

opcion = input("Elige una opcion (1-4): ")

match opcion:
    case "1":
        print("\n=== AGREGAR NOMBRE ===")
        nuevo_nombre = input("Escribe el nombre: ")
        nombres.append(nuevo_nombre)
        print(f"✓ {nuevo_nombre} agregado!")
    

    case "2":
        print("\n=== LISTA DE NOMBRES ===")
        for indice, nombre in enumerate(nombres):
            print(f"Posición {indice}: {nombre}")
    
    case "3":
        print("\n=== CAMBIAR NOMBRE ===")
        nombre_viejo = input("¿Qué nombre quieres cambiar? ")
        nombre_nuevo = input("¿Por cuál nombre lo cambias? ")
        
        if nombre_viejo in nombres:
            indice = nombres.index(nombre_viejo)
            nombres[indice] = nombre_nuevo
            print(f"✓ {nombre_viejo} cambiado por {nombre_nuevo}")
        else:
            print(f"{nombre_viejo} no existe en la lista")
    
    case "4":
            print("\n=== ELIMINAR NOMBRE ===")
            posicion = int(input("¿En qué posición está el nombre? "))
            
            if 0 <= posicion < len(nombres):
                nombre_eliminado = nombres.pop(posicion)
                print(f" {nombre_eliminado} eliminado")
            else:
                print(f" Posición {posicion} no válida")
    case _:
            print(" Opción no válida")


#¿Qué son?
#Similar a las listas, pero se escriben con paréntesis () y no puedes cambiarlas después de crearlas.
mi_fecha = (15, 3, 1990)  # día, mes, año
#¿Por qué son inmutables? #Para proteger datos que no deberían cambiar nunca. Es como escribir algo con tinta permanente.
#Situaciones útiles

#Coordenadas GPS (no deberían moverse)
#Tu fecha de nacimiento (nunca cambia)
#Un color RGB como (255, 0, 0) para rojo
#Datos de configuración fijos

numeros = (10, 20, 30, 40, 50)

# Acceder
print(numeros[0])   # 10
print(numeros[-1])  # 50

# Recorrer simple
for num in numeros:
    print(num)

# Recorrer con posición
for i, num in enumerate(numeros):
    print(f"Posición {i}: {num}")

#3. Diccionarios
#¿Qué son y cómo guardan la info?
#Son como agendas donde guardas pares de nombre → información. En vez de usar números para buscar (como en listas), usas nombres o "claves".
    mi_perfil = {
    "nombre": "Ana",
    "edad": 20,
    "ciudad": "Medellín"
} 
# MUTABILIDAD (La diferencia principal)

#Listas: Son mutables - puedes modificar, agregar o eliminar elementos después de crear la lista.
#Tuplas: Son inmutables - NO puedes modificar la tupla una vez creada.



#. Match-case
#¿Qué es y desde cuándo existe?
#Es una forma nueva de tomar decisiones cuando tienes varias opciones. Llegó en Python 3.10 (2021). Es como un menú de restaurante: según lo que pidas, te dan algo diferente.
#¿Para qué sirve?
#Para cuando tienes que comparar algo con varias opciones exactas. Es mejor que escribir un montón de if-elif.
#Diferencias con if/elif
#Usa IF cuando:

#Comparas rangos: if edad >= 18
#Tienes condiciones complejas: if edad > 18 and tiene_licencia

#Usa MATCH cuando:

#Comparas valores exactos: opciones de menú (1, 2, 3, 4)
#Tienes muchas opciones específicas

#Situaciones donde es más claro

#Menús con opciones numeradas
#Elegir según el tipo de archivo (.jpg, .pdf, .txt)
#Estados de un pedido (pendiente, enviado, entregado)
#Selector de idioma

print("=== CALCULADORA SIMPLE ===")
print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")

opcion = input("¿Qué quieres hacer? ")

match opcion:
    case "1":
        print("Vamos a sumar")
    case "2":
        print("Vamos a restar")
    case "3":
        print("Vamos a multiplicar")
    case _:
        print("Esa opción no existe")


#Por qué es más claro:

#Se lee como un menú
#No hay que repetir opcion == en cada línea
#El case _: es para "todo lo demás"
#Más fácil agregar nuevas opciones





# ============================================
# P1: LISTAS - GESTIÓN DE NOMBRES
# ============================================

# 1. CREAR LISTA INICIAL CON 5 NOMBRES
nombres = ["Ana", "Luis", "Pedro", "María", "Carlos"]

# 2. MOSTRAR MENÚ
print("═══════════════════════════════")
print("    GESTIÓN DE NOMBRES")
print("═══════════════════════════════")
print("1. Agregar un nombre")
print("2. Mostrar todos los nombres")
print("3. Cambiar un nombre")
print("4. Eliminar un nombre")
print("═══════════════════════════════")

# 3. CAPTURAR OPCIÓN
opcion = input("Elige una opción (1-4): ")

# 4. EJECUTAR ACCIÓN SEGÚN LA OPCIÓN
match opcion:   
    
    # ────────────────────────────────
    # OPCIÓN 1: AGREGAR NOMBRE
    # ────────────────────────────────
    case "1":
        print("\n═══ AGREGAR NOMBRE ═══")
        
        nuevo_nombre = input("Escribe el nombre a agregar: ")
        
        # Validar que no exista duplicado
        if nuevo_nombre in nombres:
            print(f" '{nuevo_nombre}' ya existe en la lista")
        else:
            nombres.append(nuevo_nombre)
            print(f" '{nuevo_nombre}' agregado exitosamente")
    
    # ────────────────────────────────
    # OPCIÓN 2: MOSTRAR TODOS
    # ────────────────────────────────
    case "2":
        print("\n═══ LISTA DE NOMBRES ═══")
        
        for indice, nombre in enumerate(nombres):
            print(f"Posición {indice}: {nombre}")
        
        print(f"\nTotal de nombres: {len(nombres)}")
    
    # ────────────────────────────────
    # OPCIÓN 3: CAMBIAR NOMBRE
    # ────────────────────────────────
    case "3":
        print("\n═══ CAMBIAR NOMBRE ═══")
        
        nombre_viejo = input("¿Qué nombre quieres cambiar? ")
        
        # Verificar que el nombre existe
        if nombre_viejo in nombres:
            nombre_nuevo = input("¿Por cuál nombre lo cambias? ")
            
            # Buscar la posición del nombre viejo
            indice = nombres.index(nombre_viejo)
            
            # Cambiar el nombre
            nombres[indice] = nombre_nuevo
            
            print(f"✓ '{nombre_viejo}' cambiado por '{nombre_nuevo}'")
        else:
            print(f" '{nombre_viejo}' no existe en la lista")
    
    # ────────────────────────────────
    # OPCIÓN 4: ELIMINAR NOMBRE
    # ────────────────────────────────
    case "4":
        print("\n═══ ELIMINAR NOMBRE ═══")
        
        # Mostrar primero la lista para que el usuario vea las posiciones
        print("Nombres actuales:")
        for indice, nombre in enumerate(nombres):
            print(f"  Posición {indice}: {nombre}")
        
        # Pedir la posición a eliminar
        posicion = int(input("\n¿Qué posición quieres eliminar? "))
        
        # Validar que la posición sea correcta
        if 0 <= posicion < len(nombres):
            nombre_eliminado = nombres.pop(posicion)
            print(f" '{nombre_eliminado}' eliminado de la posición {posicion}")
        else:
            print(f" Posición {posicion} no válida. Debe estar entre 0 y {len(nombres)-1}")
    
    # ────────────────────────────────
    # OPCIÓN NO VÁLIDA
    # ────────────────────────────────
    case _:
        print("\n Opción no válida. Elige entre 1 y 4")

# 5. MOSTRAR LISTA FINAL
print("\n═══════════════════════════════")
print("Lista final:", nombres)
print("═══════════════════════════════")




# ============================================
# P2: DICCIONARIOS - INVENTARIO BÁSICO
# ============================================

# 1. CREAR DICCIONARIO INICIAL
inventario = {
    "Manzana": 1.50,
    "Pan": 2.00,
    "Leche": 3.50,
    "Arroz": 4.00
}

# 2. MOSTRAR MENÚ
print("═══════════════════════════════")
print("    INVENTARIO DE PRODUCTOS")
print("═══════════════════════════════")
print("1. Agregar un producto")
print("2. Consultar precio")
print("3. Modificar precio")
print("4. Eliminar producto")
print("═══════════════════════════════")

# 3. CAPTURAR OPCIÓN
opcion = input("Elige una opción (1-4): ")

# 4. EJECUTAR ACCIÓN SEGÚN LA OPCIÓN
match opcion:
    
    # ────────────────────────────────
    # OPCIÓN 1: AGREGAR PRODUCTO
    # ────────────────────────────────
    case "1":
        print("\n═══ AGREGAR PRODUCTO ═══")
        
        nombre = input("Nombre del producto: ")
        precio = float(input("Precio: $"))
        
        inventario[nombre] = precio
        print(f" {nombre} agregado al inventario")
    
    # ────────────────────────────────
    # OPCIÓN 2: CONSULTAR PRECIO
    # ────────────────────────────────
    case "2":
        print("\n═══ CONSULTAR PRECIO ═══")
        
        nombre = input("¿Qué producto quieres consultar? ")
        
        if nombre in inventario:
            print(f" {nombre} cuesta: ${inventario[nombre]}")
        else:
            print(f" {nombre} no está en el inventario")
    
    # ────────────────────────────────
    # OPCIÓN 3: MODIFICAR PRECIO
    # ────────────────────────────────
    case "3":
        print("\n═══ MODIFICAR PRECIO ═══")
        
        nombre = input("¿Qué producto modificar? ")
        
        if nombre in inventario:
            print(f"Precio actual: ${inventario[nombre]}")
            nuevo_precio = float(input("Nuevo precio: $"))
            
            inventario[nombre] = nuevo_precio
            print(f" Precio de {nombre} actualizado a ${nuevo_precio}")
        else:
            print(f" {nombre} no existe en el inventario")
    
    # ────────────────────────────────
    # OPCIÓN 4: ELIMINAR PRODUCTO
    # ────────────────────────────────
    case "4":
        print("\n═══ ELIMINAR PRODUCTO ═══")
        
        nombre = input("¿Qué producto eliminar? ")
        
        if nombre in inventario:
            del inventario[nombre]
            print(f" {nombre} eliminado del inventario")
        else:
            print(f" {nombre} no existe en el inventario")
    
    # ────────────────────────────────
    # OPCIÓN NO VÁLIDA
    # ────────────────────────────────
    case _:
        print("\n Opción no válida")

# 5. MOSTRAR RESUMEN
print("\n═══════════════════════════════")
print("📊 RESUMEN DEL INVENTARIO")
print("═══════════════════════════════")

cantidad = len(inventario)
print(f"Productos actuales: {cantidad}")

if cantidad > 0:
    suma_precios = sum(inventario.values())
    promedio = suma_precios / cantidad
    print(f"Precio promedio: ${promedio:.2f}")
else:
    print("El inventario está vacío")

print("═══════════════════════════════")



# ============================================
# P3: TUPLAS - CATÁLOGO ESTÁTICO
# ============================================

# 1. CREAR TUPLA INICIAL
catalogo = (10, 25, 30, 45, 50, 60)

# 2. MOSTRAR MENÚ
print("═══════════════════════════════")
print("    CATÁLOGO ESTÁTICO")
print("═══════════════════════════════")
print("1. Agregar valor al final")
print("2. Reemplazar un valor")
print("3. Eliminar un valor")
print("4. Mostrar todos los valores")
print("═══════════════════════════════")

# 3. CAPTURAR OPCIÓN
opcion = input("Elige una opción (1-4): ")

# 4. EJECUTAR ACCIÓN (SIN MODIFICAR LA TUPLA ORIGINAL)
match opcion:
    
    # ────────────────────────────────
    # OPCIÓN 1: "AGREGAR" AL FINAL
    # ────────────────────────────────
    case "1":
        print("\n═══ AGREGAR VALOR ═══")
        
        nuevo_valor = int(input("Valor a agregar: "))
        
        # Crear nueva tupla con el valor agregado
        nueva_tupla = catalogo + (nuevo_valor,)
        
        print(f"\nTupla original: {catalogo}")
        print(f"Nueva tupla:    {nueva_tupla}")
        print("(La tupla original NO se modificó)")
    
    # ────────────────────────────────
    # OPCIÓN 2: "REEMPLAZAR" UN VALOR
    # ────────────────────────────────
    case "2":
        print("\n═══ REEMPLAZAR VALOR ═══")
        
        posicion = int(input("¿En qué posición? (0-5): "))
        
        if 0 <= posicion < len(catalogo):
            nuevo_valor = int(input("Nuevo valor: "))
            
            # Convertir a lista, modificar, reconvertir a tupla
            temp = list(catalogo)
            temp[posicion] = nuevo_valor
            nueva_tupla = tuple(temp)
            
            print(f"\nTupla original: {catalogo}")
            print(f"Nueva tupla:    {nueva_tupla}")
            print("(La tupla original NO se modificó)")
        else:
            print(f" Posición {posicion} no válida")
    
    # ────────────────────────────────
    # OPCIÓN 3: "ELIMINAR" UN VALOR
    # ────────────────────────────────
    case "3":
        print("\n═══ ELIMINAR VALOR ═══")
        
        posicion = int(input("¿Qué posición eliminar? (0-5): "))
        
        if 0 <= posicion < len(catalogo):
            # Usar slicing para crear nueva tupla sin ese elemento
            nueva_tupla = catalogo[:posicion] + catalogo[posicion+1:]
            
            print(f"\nTupla original: {catalogo}")
            print(f"Nueva tupla:    {nueva_tupla}")
            print("(La tupla original NO se modificó)")
        else:
            print(f" Posición {posicion} no válida")
    
    # ────────────────────────────────
    # OPCIÓN 4: MOSTRAR TODOS
    # ────────────────────────────────
    case "4":
        print("\n═══ VALORES DEL CATÁLOGO ═══")
        
        for indice, valor in enumerate(catalogo):
            print(f"Posición {indice}: {valor}")
    
    # ────────────────────────────────
    # OPCIÓN NO VÁLIDA
    # ────────────────────────────────
    case _:
        print("\n Opción no válida")

# 5. CÁLCULOS MANUALES (SIEMPRE SE MUESTRAN)
print("\n═══════════════════════════════")
print(" ANÁLISIS DEL CATÁLOGO")
print("═══════════════════════════════")

# ─────────────────────────────
# CALCULAR EL MAYOR (manual)
# ─────────────────────────────
mayor = catalogo[0]
for valor in catalogo:
    if valor > mayor:
        mayor = valor

# ─────────────────────────────
# CALCULAR EL MENOR (manual)
# ─────────────────────────────
menor = catalogo[0]
for valor in catalogo:
    if valor < menor:
        menor = valor

# ─────────────────────────────
# CALCULAR LA SUMA (manual)
# ─────────────────────────────
suma_total = 0
for valor in catalogo:
    suma_total = suma_total + valor

# ─────────────────────────────
# ENCONTRAR POSICIÓN DEL MAYOR
# ─────────────────────────────
posicion_mayor = 0
for indice, valor in enumerate(catalogo):
    if valor == mayor:
        posicion_mayor = indice

# MOSTRAR RESULTADOS
print(f"Valor mayor: {mayor}")
print(f"Valor menor: {menor}")
print(f"Suma total: {suma_total}")
print(f"Posición del mayor: {posicion_mayor}")
print("═══════════════════════════════")


