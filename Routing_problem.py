# -*- coding: utf-8 -*-
"""
Created on Sun Mar 13 19:15:36 2022

@author: santi
"""
import numpy as np
import matplotlib.pyplot as plt
import timeit




Dpc=5 # Peso ponderado de la distancia media
Opc=2 # Peso ponderado de la orientacion 

###############################################################################
###############################################################################
################################# Make points #################################
###############################################################################
###############################################################################
plt.cla() # Borra el plot window
prnge=50 # Cantidad de puntos
x=prnge*np.random.rand(1,prnge) # Crea las ubicaciones en x de los puntos
y=prnge*np.random.rand(1,prnge) # Crea las ubicaciones en y de los puntos
x=x[0] # Toma el vector de ubicacion de los puntos en x
y=y[0] # Toma el vector de ubicacion de los puntos en y

conmat=np.random.rand(prnge,prnge) # crea una matriz de numeros aleatorios

plt.scatter(list(x),list(y),color='red') # Grafica los puntos

for i in range(0,prnge): # Pone etiquetas en los puntos
    point=str(i)
    plt.text(x[i],y[i],point,fontsize=16)
    
plt.axis('equal') # Escala el grafico de manera equivalente
plt.title('City map',fontsize=16) # Da nombre al grafico
###############################################################################
###############################################################################
################################# Make paths ##################################
###############################################################################
###############################################################################

# Crea las vias que existen entre puntos

for i in range(0,prnge):
    for j in range(0,prnge):
        if conmat[i][j]<0.1*prnge and (x[i]-x[j])**2 + (y[i]-y[j])**2 > (prnge*0.5)**2: 
            conmat[i][j]=0
        else:
            conmat[i][j]=conmat[i][j]
            plt.plot([x[i],x[j]],[y[i],y[j]],'--',color='green')
plt.pause(0.01)       

###############################################################################
###############################################################################
############################ Select points ####################################
###############################################################################
###############################################################################


# Selecciona el punto de partida en la grafica
sp=(plt.ginput())[0]
ith1=10**100
for i in range(0,prnge):
    if (sp[0]-x[i])**2 + ((sp[1]-y[i])**2)<ith1:
        spt=i
        ith1=(sp[0]-x[i])**2 + ((sp[1]-y[i])**2)

plt.plot(x[spt],y[spt],'o',color='blue')
plt.pause(0.001)

# Selecciona el punto de fin en la grafica
ep=(plt.ginput())[0]
ith2=10**100        
for i in range(0,prnge):        
    if (ep[0]-x[i])**2 + ((ep[1]-y[i])**2)<ith2:
        ept=i
        ith2=(ep[0]-x[i])**2 + ((ep[1]-y[i])**2)        
        
plt.plot(x[ept],y[ept],'o',color='blue')
plt.pause(0.001)


sp=spt # Define el indice en el que empieza el recorrido
ep=ept # Define el indice en el que finaliza el recorrido
###############################################################################
###############################################################################
############################## Path tracing ###################################
###############################################################################
###############################################################################
start = timeit.default_timer()
  
it=0 # Inicia la cantidad de iteraciones en 0
path=[] # Inicia el vector en el que se guardan los indices del recorrido

while not (ep in path):
    path=[]
    path.append(sp)
    stp=len(x)
    while not (ep in path) and it<prnge:
        ith=10**100 # Base inicial para el condicional
        for i in range(0,prnge):
            distancesp=np.sqrt((x[sp]-x[i])**2 + (y[sp]-y[i])**2) # Distancia entre el punto de partida actual y el punto de evaluacion
            distanceep=np.sqrt((x[ep]-x[i])**2 + (y[ep]-y[i])**2) # Distancia entre el punto final y el punto de evaluacion
            avdist=(distancesp+distanceep)/2 # Promedio de distancias 
            pathio=conmat[sp][i] # Factor de trabajo medio del recorrido e indicacion de si existe un camino
            avwork=avdist*pathio # Trabajo medio del recorrido
            dircetion=np.dot(np.array([x[i]-x[sp],y[i]-y[sp]]),np.array([x[ep]-x[sp],y[ep]-y[sp]])) # Orientacion del camino
            pocons=(avwork*Dpc)-((1/dircetion)*Opc) # Condicion ponderada 
            if (pocons < ith) and (not i in path) and (pathio>0) and i!=stp:
                nxp=i # Indica que el camino a seguir esta en el nodo actual si cumple con la condicion
                ith=pocons # Indica el nuevo mejor trayecto
        if not nxp in path:
            path.append(nxp) # Si el camino a seguir no esta en la lista lo anade
            sp=nxp # Cambia el nodo siguiente por el punto de partida actual
            
            #Calcula la distancia total del recorrido
        distances=[] 
        works=[]
        for pts in range(1,len(path)):
            pathlength=np.sqrt((x[path[pts]]-x[path[pts-1]])**2 + (y[path[pts]]-y[path[pts-1]])**2)
            pathwork=pathlength*conmat[path[pts-1]][path[pts]]
            distances.append(pathlength)
            works.append(pathwork)
        it=it+1 # Suma la iteracion
        if it>prnge+1:
            stp=nxp
    
tdistance=sum(distances)
twork=sum(works)
###############################################################################
###############################################################################
############################### Path plotting #################################
###############################################################################
###############################################################################
stop = timeit.default_timer()       
print('Time: ', stop - start)      
# Grafica el recorrido
for i in range(0,len(path)-1):
    plt.plot([x[path[i]],x[path[i+1]]],[y[path[i]],y[path[i+1]]],color='red',linewidth=5)
    plt.pause(0.1)
    
# Muestra en el grafico la distancia total recorrida
string='Total distance: ' +str(tdistance)
plt.text(prnge+1,prnge+1,string,fontsize=16)

# Muestra en el grafico la energia total del recorrido
string='Total energy: ' +str(twork)
plt.text(prnge+1,prnge-3,string,fontsize=16)

