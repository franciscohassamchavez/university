CREATE TABLE CLIENTE(

cliente_id SMALLINT AUTO_INCREMENT COMMENT 'identificador del cliente' PRIMARY KEY,
cliente_nombre VARCHAR(30) NOT NULL COMMENT 'nombre del cliente',
cliente_primer_apellido VARCHAR(30) NOT NULL COMMENT 'primer apellido del cliente',
cliente_segundo_apellido VARCHAR(30) NOT NULL COMMENT 'segundo apellido del cliente',
cliente_dni VARCHAR(30) NOT NULL UNIQUE COMMENT 'identificacion oficial del cliente',
cliente_telefono VARCHAR(10) NOT NULL UNIQUE COMMENT 'telefono del cliente',
cliente_email VARCHAR(30) NOT NULL UNIQUE COMMENT 'correo electronico del cliente',
cliente_contacto VARCHAR(30) NOT NULL UNIQUE COMMENT 'contacto alterno del cliente'

);

CREATE TABLE AGENTE(

agente_id SMALLINT AUTO_INCREMENT COMMENT 'identificador del agente' PRIMARY KEY,
agente_nombre VARCHAR(30) NOT NULL COMMENT 'nombre del agente',
agente_primer_apellido VARCHAR(30) NOT NULL COMMENT 'primer apellido del agente',
agente_segundo_apellido VARCHAR(30) NOT NULL COMMENT 'segundo apellido del agente',
agente_telefono VARCHAR(10) NOT NULL UNIQUE COMMENT 'telefono del agente',
agente_email VARCHAR(30) NOT NULL UNIQUE COMMENT 'correo electronico del agente'

);

CREATE TABLE ESTADO(

estado_id INT AUTO_INCREMENT COMMENT 'identificador del estado' PRIMARY KEY,
nombre_estado VARCHAR(30) NOT NULL COMMENT 'nombre del estado'

);

CREATE TABLE CIUDAD(

ciudad_id INT AUTO_INCREMENT COMMENT 'identificador de la ciudad' PRIMARY KEY,
nombre_ciudad VARCHAR(30) NOT NULL COMMENT 'nombre de la ciudad',
estado_id INT,
FOREIGN KEY (estado_id) REFERENCES ESTADO(estado_id)


);

CREATE TABLE TRANSPORTE(

transporte_id INT AUTO_INCREMENT COMMENT 'identificador del transporte' PRIMARY KEY,
tipo_transporte VARCHAR(30) NOT NULL COMMENT 'identificador del transporte',
compañia VARCHAR(30) NOT NULL COMMENT 'nombre de la compañia del transporte',
numero_personas VARCHAR(100) NOT NULL COMMENT 'numero de personas que usaran el transporte'

);

CREATE TABLE TOUR(

tour_id SMALLINT AUTO_INCREMENT COMMENT 'identificador del tour' PRIMARY KEY,
nombre_tour VARCHAR(30) NOT NULL COMMENT 'nombre tour', 
fecha_salida timestamp NOT NULL,
descripcion_tour VARCHAR(120) NOT NULL COMMENT 'pequeña descripcion del tour',
transporte_id INT,

FOREIGN KEY (transporte_id) REFERENCES TRANSPORTE(transporte_id)

);

CREATE TABLE TOURCIUDAD(

tour_id SMALLINT,
ciudad_id INT,

FOREIGN KEY (tour_id) REFERENCES TOUR(tour_id),
FOREIGN KEY (ciudad_id) REFERENCES CIUDAD(ciudad_id)

);

CREATE TABLE RESERVACION(

reservacion_id SMALLINT AUTO_INCREMENT COMMENT 'identificador de la reservacion' PRIMARY KEY,
cliente_id SMALLINT,
agente_id SMALLINT,
tour_id SMALLINT,
fecha_reservacion timestamp NOT NULL,
costo_total VARCHAR(10) NOT NULL COMMENT 'costo total de la reservacion',
fecha_limite_pago timestamp NOT NULL,
cantidad_pagada VARCHAR(10) NOT NULL,
fecha_ultimo_pago timestamp NOT NULL,
cancelacion BOOLEAN NOT NULL COMMENT 'SI SE CANCELÓ O NO (1 SÍ 0 NO)',
fecha_limte_cancelacion timestamp NOT NULL,
liquidado BOOLEAN NOT NULL COMMENT 'SI ESTA LIQUIDADO (1 SÍ 0 NO)',

FOREIGN KEY (cliente_id) REFERENCES CLIENTE(cliente_id),
FOREIGN KEY (agente_id) REFERENCES AGENTE(agente_id),
FOREIGN KEY (tour_id) REFERENCES TOUR(tour_id)

);

CREATE TABLE VIAJERO(

viajero_id SMALLINT AUTO_INCREMENT COMMENT 'identificador de la reservacion' PRIMARY KEY,
reservacion_id SMALLINT,
viajero_nombre VARCHAR(30) NOT NULL COMMENT 'nombre del viajero',
viajero_primer_apellido VARCHAR(30) NOT NULL COMMENT 'primer apellido del viajero',
viajero_segundo_apellido VARCHAR(30) NOT NULL COMMENT 'segundo apellido del cliente',
viajero_email VARCHAR(30) NOT NULL UNIQUE COMMENT 'correo electronico del viajero',

FOREIGN KEY (reservacion_id) REFERENCES RESERVACION(reservacion_id)


);

INSERT INTO CLIENTE (cliente_nombre,cliente_primer_apellido,cliente_segundo_apellido,cliente_dni,cliente_telefono,cliente_email,cliente_contacto)
VALUES('Abrahan','Mojica','Milian','INE','4437248954','thekimen@gmail.com','hassam');

INSERT INTO AGENTE (agente_nombre,agente_primer_apellido,agente_segundo_apellido,agente_telefono,agente_email)
VALUES('Hassam','Chavez','Barboza','4431342029','franciscoha1921@gmail.com');

INSERT INTO ESTADO (nombre_estado) VALUES('Michoacán'); 
INSERT INTO ESTADO (nombre_estado) VALUES('Jalisco');

INSERT INTO CIUDAD (nombre_ciudad, estado_id) VALUES('Morelia',1);
INSERT INTO CIUDAD (nombre_ciudad, estado_id) VALUES('Tacambaro',1);
INSERT INTO CIUDAD (nombre_ciudad, estado_id) VALUES('Guadalajara',2);
INSERT INTO CIUDAD (nombre_ciudad, estado_id) VALUES('Zapopan',2);

INSERT INTO TRANSPORTE (tipo_transporte,compañia,numero_personas) VALUES('Terrestre','ETN','1');

INSERT INTO TOUR (nombre_tour,fecha_salida,descripcion_tour,transporte_id) VALUES('ZONAMETJAL','2023-12-12 04:00:00','VIAJE POR LA ZONA METRTOPOLITANA DE JALISCO',1);

INSERT INTO TOURCIUDAD (tour_id,ciudad_id) VALUES(1,3);
INSERT INTO TOURCIUDAD (tour_id,ciudad_id) VALUES(1,4);

INSERT INTO RESERVACION (cliente_id,agente_id,tour_id,fecha_reservacion,costo_total,fecha_limite_pago,cantidad_pagada,fecha_ultimo_pago,cancelacion,fecha_limte_cancelacion,liquidado) 
VALUES(1,1,1,'2023-06-06 06:00:00','2000','2023-07-07 09:00:00','1000','2023-06-12 06:00:00',0,'2023-06-06 09:00:00',0);

INSERT INTO VIAJERO (reservacion_id,viajero_nombre,viajero_primer_apellido,viajero_segundo_apellido,viajero_email) 
VALUES(1,'Arturo','Ruiz','Garcia','arturoelectronico@gmail.com');