%Definir la función de transferencia continua
numerador = [0.033057];
denominador = [0.000049, 0.000391, 0.002058];
G_s = tf(numerador, denominador)

%Discretización del sistema
h = 0.001; 
G_z = c2d(G_s, h)

%Kp calculado
K = 10;

%Sistema en lazo cerrado
G_cl = feedback(K * G_z, 1);

%Simulación del sistema
t = 0:h:5; %Tiempo de simulación (5 segundos)
entrada = ones(size(t)); %Entrada escalón
salida = lsim(G_cl, entrada, t);

%Graficar la respuesta
figure;
plot(t, salida, 'LineWidth', 1.5);
xlabel('Tiempo (s)');
ylabel('Salida');
title('Respuesta del sistema en lazo cerrado con Kp calculado');
grid on;

%Obtener información de la respuesta al escalón
info = stepinfo(G_cl, 'RiseTimeLimits', [0.1, 0.9]); % Límite de tiempo de subida al 10%-90%
disp('Información de la respuesta al escalón:');
disp(info);

%Calcular error estacionario
valor_final = salida(end); % Último valor de la salida simulada
error_estacionario = abs(1 - valor_final); % Suponiendo entrada escalón unitario
disp(['Error estacionario: ', num2str(error_estacionario)]);