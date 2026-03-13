import math
import random

def puntos():
    puntos = [[0 for _ in range(2)]for _ in range(200)]
    for i in range(len(puntos)):
      for j in range(len(puntos[0])):
         puntos[i][j] = random.randint(1,100)
    return puntos
punto = puntos()
print(punto)

def calcular_distacia(x1, x2, y1, y2 ):
   distacia = math.sqrt(((x2 - x1) ** 2) + ((y2-y1)**2))

   return distacia

def cal_prom(puntos):
    sumax = 0
    sumay = 0
    for i in puntos:
        sumax += i[0]
        sumay += i[1]

    promediox = sumax / len(puntos)
    promedioy = sumay / len(puntos)

    return [promediox, promedioy]

def generar_centride(k):
    centroides =  [[0 for _ in range(2)]for _ in range(k)]
    for i in range(k):
      for j in range(2):
        centroides[i][j] = random.randint(1, 100)
    return centroides
def kmedia():
    k = 5
    centroide = generar_centride(k)
    punto = puntos()
    contador = 0
    while True:
        contador += 1
        centroide_antiguos = [list(c)for c in centroide]
   #calculamos distacia
        clousters = [[]for _ in range(k)]
        for i in range(len(punto)):
            distancia_minima = float('inf')
            centroide_actual = -1
            for j in range(len(centroide)):
                x1 = punto[i][0]
                y1 = punto[i][1]
                x2 = centroide[j][0]
                y2 = centroide[j][1]
                distacia = calcular_distacia(x1, x2, y1, y2)
                if distacia < distancia_minima:
                    distancia_minima = distacia
                    centroide_actual = j
            clousters[centroide_actual].append(punto[i])

        for i in range(k):
            if(len(clousters)> 0):
                centroide[i] = cal_prom(clousters[i])
        if centroide == centroide_antiguos:
            break
    print(contador)

    return clousters, centroide

clouster_final, centroides_final = kmedia()


import matplotlib.pyplot as plt

def plotear_colores(clousters, centroides):
    
    for i in range(len(clousters)):
        grupo = clousters[i]
        
        
        if len(grupo) > 0:
            x_p = [p[0] for p in grupo]
            y_p = [p[1] for p in grupo]
            plt.scatter(x_p, y_p, marker='o', label=f'Grupo {i+1}')

    x_c = [c[0] for c in centroides]
    y_c = [c[1] for c in centroides]
    plt.scatter(x_c, y_c, marker='X', s=200, c='black', label='Centroides')

    plt.title("Visualización de K-Medias")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.legend()
    plt.grid()
    plt.show()

# Llamada final para graficar mandando los clústeres directamente
plotear_colores(clouster_final, centroides_final)