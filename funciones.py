import random
def registrar_empelado(id, nombre,documento,contraseña):
    empleado={}
    empleado["id"]=id
    empleado["nombre"]=nombre
    empleado["documento"]=documento
    empleado["contraseña"]=contraseña
    return empleado

def acceder_plataforma(documento,documento_bd,contraseña,contraseña_bd):
    for intento in range (3):
        if documento==documento_bd and contraseña==contraseña_bd:
            print(f"Bienvenido")
            return True
        else:
            print(f"Intento fallido, te quedan {intento} intentos")
    return False

def simular_medicion (numero_medidas,rango_inicial,rango_final):
    mediciones=[]
    for _ in range (numero_medidas):
        medida=random.randint(rango_inicial,rango_final)
        mediciones.append(medida)
    return mediciones

def calcular_promedio(mediciones):
    # suma=0
    # for medicion in mediciones:
    #     suma+=mediciones
    # promedio=suma/len(mediciones) // version junior
    #version senior ↓↓↓↓
    return sum(mediciones)/len(mediciones)

def clasificar_medida(promedio):
    if promedio<250:
        print(f"Apagar sistema")     
    elif promedio<=400:
        print(f"Todo Ok")    
    elif promedio>400:
        print(f"Alerta, huyannnnn")
    else:
        print(f"Revisa los datos!!")
    
    