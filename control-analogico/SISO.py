import numpy as np
import control
import matplotlib.pyplot as plt
from matplotlib.offsetbox import AnchoredText

def retroUnitaria():
    eqden[n] = eqden[n] + 1
    
def retroPol():
    
    while True:
     try:
        maux = int(input('Ingresar el grado del polinomio de retroalimentación: '))
        if maux>=0:
            print("El grado del poliniomio es:",maux)
            break
     except ValueError:
        print('Por favor ingrese un valor entero positivo.')
        
    eqaux = []
    for i in range(n,-1,-1):
     while True:
      try:
        ele = float(input("Ingresar el valor de a[%i]:"%(i)))
        eqaux.append(ele)
        while (eqaux[0]==0):
            eqaux = []
            print("Ingrese un numero distinto de 0 para el primer coeficiente.")
            ele = float(input('Ingresar el valor de b[%i]:'%(i)))
            eqaux.append(ele)    
        break
      except ValueError:
        print('Por favor ingrese un numero real.')
        
    eqdeno = np.polymul(eqdenla,eqaux)
    eqdeno[-1] = eqdeno[-1] + 1 
    return eqdeno
    
def graficarseparadas():
    etlc = "VFLC:"+str(vflc)
    etla = "VFLA:"+str(vfla)
    fig, axs = plt.subplots(2)
    fig.suptitle("Respuestas a escalon")
    t, y = control.step_response(Hlc)
    t2, y2 = control.step_response(Hla)

    axs[0].plot(t,y*escalon,color='r')
    axs[0].set_title('Lazo cerrado')
    axs[0].xaxis.set_visible(False)
    axs[0].axhline(y=escalon, color='g', xmin=0.0)
    axs[0].grid()
    at = AnchoredText(etlc, prop=dict(size=8), frameon=True, loc='lower right')
    at.patch.set_boxstyle("round,pad=0.,rounding_size=0.2")
    axs[0].add_artist(at)

    axs[1].plot(t2,y2*escalon,color='b')
    axs[1].set_title('Lazo abierto')
    axs[1].axhline(y=escalon, color='g', xmin=0.0)
    axs[1].grid()
    att = AnchoredText(etla, prop=dict(size=8), frameon=True, loc='lower right')
    att.patch.set_boxstyle("round,pad=0.,rounding_size=0.2")
    axs[1].add_artist(att)

def graficarjuntas():
    etlc = "VFLC:"+str(vflc)
    etla = "VFLA:"+str(vfla)
    t, y = control.step_response(Hlc)
    t2, y2 = control.step_response(Hla)
    plt.plot(t, y*escalon, label=etlc)
    plt.plot(t2,y2*escalon,label=etla)
    plt.ylabel('AMPLITUD')
    plt.xlabel('TIEMPO [s]')
    plt.axhline(y=escalon, color='r', xmin=0.0)
    plt.legend(loc='lower right')
    plt.grid()
    plt.show()
    
def graficarjuntasRampa(eqdenrampla,eqdenramplc):
    Tf = 6
    T=np.arange(0,Tf,0.1)
    eqdenrampla.append(0)
    eqdenramplc.append(0)
    
    fig1, axs1 = plt.subplots(2)
    fig1.suptitle("Respuestas a rampa")
    
    
    funrampla = control.tf(eqnum,eqdenrampla)
    trla,yrla=control.step_response(funrampla,T)
    
    funramplc = control.tf(eqnum,eqdenramplc)
    trlc, yrlc = control.step_response(funramplc,T)
    
    axs1[0].plot(trlc,yrlc,color='g',label='respuesta rampa')
    axs1[0].plot(trlc,trlc,color='r',label='entrada rampa')
    axs1[0].set_title('Lazo cerrado')
    axs1[0].xaxis.set_visible(False)
    axs1[0].legend()
    axs1[0].grid()
    
    axs1[1].plot(trla,yrla,color='g',label='respuesta rampa')
    axs1[1].plot(trla,trla,color='r',label='entrada rampa')
    axs1[1].set_title('Lazo abierto')
    axs1[1].legend()
    axs1[1].grid()

def pulso():
    t = np.linspace(1,10,1000)
    x = np.cos(6*np.pi*t)
    x_pulso = np.sign(x)
    plt.plot(t,x_pulso,label='Función Pulso')
    plt.legend()
    plt.xlabel('Tiempo [s]')
    plt.ylabel('Amplitud')
    plt.xlim(1,2)
    plt.grid()
                        
while True:
    try:
        m = int(input('Ingresar el valor de m: '))
        if m>=0:
            print("El valor de m es:",m)
            break
    except ValueError:
        print('Por favor ingrese un valor entero positivo.')
        
while True:
    try:
        n = int(input('Ingresar el valor de n: '))
        if n>0 and n>=m:
            print("El valor de n es:",n)
            break
    except ValueError:
        print('Por favor ingrese un valor entero positivo.')
        
eqnum = []
for i in range(m,-1,-1):
    while True:
     try:
        ele = float(input('Ingresar el valor de b[%i]:'%(i)))
        eqnum.append(ele)
        while (eqnum[0]==0):
            eqnum = []
            print("Ingrese un numero distinto de 0 para el primer coeficiente.")
            ele = float(input('Ingresar el valor de b[%i]:'%(i)))
            eqnum.append(ele)            
        break
     except ValueError:
        print('Por favor ingrese un numero real.')
    
eqden = []
for i in range(n,-1,-1):
    while True:
     try:
        ele = float(input("Ingresar el valor de a[%i]:"%(i)))
        eqden.append(ele)
        while (eqden[0]==0):
            eqden = []
            print("Ingrese un numero distinto de 0 para el primer coeficiente.")
            ele = float(input('Ingresar el valor de b[%i]:'%(i)))
            eqden.append(ele)    
        break
     except ValueError:
        print('Por favor ingrese un numero real.')
        
eqdenla = eqden.copy()
eqdenrampla = eqden.copy()
        
#LAZO CERRADO
while True:
    try:
        q = int(input('Ingresar 1 si quieres analizar el sistema en LC con retroalimentacion unitaria, ingresar 2 para retroalimentacion con polinomio:'))
        if q==1 or q==2:
            if q==1:
                print("Elegiste analizar el sistema con retroalimentacion unitaria")
                retroUnitaria()
                break
                
            else:
                print("Elegiste analizar el sistema con retroalimentacion con polinomio")
                eqden = retroPol()
                break
                
    except ValueError:
        print("EPor favor inggresa una opcion valida") 
        
eqdenramplc = eqden.copy()
       
Hlc = control.tf(eqnum , eqden)
print ('La funcion de transferencia en lazo cerrado H(s) es:', Hlc)
zlc = control.zero(Hlc)
print ('Los ceros en lazo cerrado son:', zlc)
plc = control.pole(Hlc)
print ('Los polos en lazo cerrado son', plc)
control.pzmap(Hlc)
plt.show()
plt.clf()

if (all(plc.real<0)):
    print("El sistema en lazo cerrado es estable")
    print("El valor más proximo a cero de los polos en lazo cerrado es",max(plc.real))

elif(any(plc.real==0)):
    print("El sistema en lazo cerrado tienda a la inestabilidad")
    
else:
    print("El sistema en lazo cerrado es inestable")
    
vflc=eqnum[m]/eqden[-1] #valor final lazo cerrado
print('Valores lazo cerrado',control.step_info(Hlc))

print("\n")
    
#LAZO ABIERTO
Hla = control.tf(eqnum , eqdenla)
print ('La funcion de transferencia en lazo abierto H(s) es:', Hla)
zla = control.zero(Hla)
print ('Los ceros en lazo abierto son:', zla)
pla = control.pole(Hla)
print ('Los polos en lazo abierto son:', pla)
control.pzmap(Hla)
plt.show()
plt.clf()

if (all(pla.real<0)):
    print("El sistema en lazo abierto es estable")
    print("El valor más proximo a cero de los polos en lazo abierto es",max(pla.real))

elif(any(pla.real==0)):
    print("El sistema en lazo abierto tienda a la inestabilidad")
    
else:
    print("El sistema en lazo abierto es inestable")

vfla=eqnum[m]/eqdenla[n] #valor final lazo abierto
print('Valores lazo abierto:',control.step_info(Hla))

escalon = float(input('Ingresar la magnitud A del escalón: '))

if(escalon==1):
    print("El escalón es unitario")

else:
    print("El escalón es de magnitud:",escalon)

if(abs(vfla-vflc)<5):
   graficarseparadas()

else:
    graficarjuntas()

#pulso()
#graficarjuntasRampa(eqdenrampla,eqdenramplc)







    

    
