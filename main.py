#########################################################################################
# Gimnasio / Centro Deportivo
# Actividades = [nombre actividad, categoría, duración min, nivel, instructor, requiere equipamiento propio]
actividades = {
    'A01': ['Yoga Dinámico', 'Bienestar', 60, 'Principiante', 'Ana Gómez', False],
    'A02': ['Crossfit Pro', 'Fuerza', 50, 'Avanzado', 'Carlos Plaza', True],
    'A03': ['Pilates Reformer', 'Bienestar', 45, 'Intermedio', 'Elena Marín', False],
    'A04': ['Spinning HIIT', 'Cardio', 45, 'Intermedio', 'Luis Fuentes', False],
    'A05': ['Zumba Fitness', 'Cardio', 60, 'Principiante', 'Luis Fuentes', False],
}

# Comercial_Actividades = [valor mensualidad, cupos máximos por clase]
comercial_actividades = {
    'A01': [80000, 30],
    'A02': [70000, 20],
    'A03': [50000, 10],
    'A04': [43000, 10],
    'A05': [30000, 30],
}
#########################################################################################
#Funcion 1
def cantidad_cupos_por_nivel(nivel):
    cant=0
    for clave,valor in actividades.items():
        if valor[3].lower()==nivel.lower():
            cant+=comercial_actividades[clave][1]
    if cant==0:
        print("No existen cupos para este nivel")
    else:
        print(f"Tienes {cant} cupos para el nivel {nivel}")

#Funcion 2
def actividades_por_categoria(cate):
    lista=[]
    for clave,valor in actividades.items():
        if valor[1].lower()==cate.lower():
            nombre=valor[0]
            nivel=valor[3]
            precio=comercial_actividades[clave][0]
            lista.append([nombre+"-"+nivel+"-"+str(precio)])
    if len(lista)==0:
        print("No existen actividades con esa categoria")
    else:
        lista.sort()
        print(lista)

#Funcion 3
def actualizar_mensualidad(codigo,nuevo_valor):
    if codigo in actividades:
        comercial_actividades[codigo][0]=nuevo_valor
        return True
    return False

#########################################################################################
#Validaciones
def ValidarCodigo(codigo):
    if len(codigo.strip())==3:
        return True
    return False

def ValidaNombre(nombre):
    if len(nombre.strip())>=2:
        return True
    return False

def ValidaCategoria(cate):
    if len(cate.strip())>=5:
        return True
    return False

def ValidaDuracion(dura):
    try:
        d=int(dura)
        if d>=10 and d<=90:
            return True
        return False
    except:
        return False

def ValidaNivel(nivel):
    if nivel.lower() in ("principiante","intermedio","avanzado"):
        return True
    return False

def ValidaInstructor(instructor):
    if len(instructor.strip())>=2:
        return True
    return False

def ValidEquipamiento(equi):
    if equi.lower() in ("s","n"):
        return True
    return False

def ValidaPrecio(precio):
    try:
        p=int(precio)
        if d>=20000 and d<=100000:
            return True
        return False
    except:
        return False

def ValidaCupos(cupos):
    try:
        c=int(cupos)
        if d>0:
            return True
        return False
    except:
        return False
#########################################################################################
#Funcion 4


#Funcion 5
def eliminar_actividad(codigo):
    if codigo in actividades:
        del comercial_actividades[codigo]
        del actividades[codigo]
        return True
    return False
#########################################################################################
def menu():
    print('''
        ==Gimnasio==
        1.- Cantidad de cupos por nivel
        2.- Listar actividades por categoria
        3.- Actualizar precio mensualidad
        4.- Agregar actividad
        5.- Eliminar actividad
        6.- Salir
        ''')

def seleccione():
    menu()
    try:
        op=int(input("Seleccione: "))
        return op
    except:
        return 0

while True:
    opcion=seleccione()
    match opcion:
        case 1:
            while True:
                nivel=input("Ingrese el nivel: ")
                cantidad_cupos_por_nivel(nivel)
                resp=input("Desea realizar otro proceso? (s/n): ").lower()
                if resp in ("n","no"):
                    break
        case 2:
            while True:
                cate=input("Ingrese categoria: ")
                actividades_por_categoria(cate)
                resp=input("Desea realizar otro proceso? (s/n): ").lower()
                if resp in ("n","no"):
                    break
        case 3:
            while True:
                try:
                    codigo=input("Ingrese codigo de la actividad").strip().lower()
                    nuev_precio=int(input("Ingrese el nuevo valor"))
                    if nuev_precio>0:
                        resp=actualizar_mensualidad(codigo,nuev_precio)
                        if resp==True:
                            print("Actualizo")
                        else:
                            print("No actualizo")
                    else:
                        print("Precio debe ser mayor a 0")
                except:
                    print("Ingrese numeros")
                resp=input("Desea repetir el proceso? (s/n): ").lower()
                if resp in ("n","no"):
                    break
        case 4:
            print("-")
        case 5:
            while True:
                codigo=input("Ingrese codigo a eliminar").strip().lower()
                resp=eliminar_actividad(codigo)
                if resp==True:
                    print("Elimino actividad")
                else:
                    print("No elimino actividad")
                resp=input("Desea repetir el proceso? (s/n): ").lower()
                if resp in ("n","no"):
                    break
        case 6:
            print("Adios")
        
