import numpy as np
import control
import matplotlib.pyplot as plt

T_delay = 0.125 #Valor del retardo
n_pade = 30
(num_pade,den_pade )=control.pade(T_delay,n_pade )

H_pade = control.tf( num_pade , den_pade )

num = np.array (35030*2300)
den = np.array([1,8.4,56.96])
H_without_delay = control.tf( num , den )


H_with_delay = control.series( H_pade , H_without_delay )

print('Función de transferencia sin control:\n',H_without_delay*(1/2300)/1)
(t,y) = control.step_response(H_with_delay)
plt.plot(t,y) 
plt.title('Respuesta a escalón 2300 sin controlador')
plt.xlabel( 't [ s ] ')
plt.legend()
plt.grid()
plt.show()
plt.clf()
print('\nValores sin controlador:\n',control.step_info(H_with_delay))

K=num/den[-1] #valor final
print('\nValor final (K):',K)
K06=K*0.632
K02=K*0.283
t1=np.interp(K02,y,t)
t2=np.interp(K06,y,t)
tao=1.5*(t2-t1)
print('Valor Tao:',tao)
L=t2-tao
print('Valor L:',L)
R=K/tao
print('Valor R:',R)
Kc=1/R*L
print("Factor para controlador Kc:",Kc)
errestadoestable=(1/1+Kc)
print("Error",errestadoestable)
ll=num*Kc
print('\nValor de A*Kc:\n',den[-1]+ll)
nuevonum=np.array(num*Kc)
nuevoden=np.array([1,8.4,58.51])
H_without_delay2 = control.tf( nuevonum , nuevoden )
print('\nFunción de transferencia con control P:\n',H_without_delay2)

H_with_delay2 = control.series( H_pade , H_without_delay2 )

(t1,y1) = control.step_response( H_with_delay2*2300) 
plt.plot(t1,y1)
plt.title('Respuesta a escalón 2300rpm con control P')
plt.xlabel( 't [ s ] ')
plt.grid()
plt.show()
plt.clf()
print('\nValores con controlador para:\n',control.step_info(H_with_delay2))
polos=control.pole(H_without_delay2)
ceros=control.zeros(H_without_delay2)
print("\nPolos:\n",polos)
print("\nCeros:\n",ceros)

if (all(polos.real<0)):
    print("\nEl sistema en lazo cerrado es estable")
    print("El valor más proximo a cero de los polos en lazo cerrado es",max(polos.real))

elif(any(polos.real==0)):
    print("El sistema en lazo cerrado tienda a la inestabilidad")
    
else:
    print("El sistema en lazo cerrado es inestable")

