CREATE TABLE envios (
 id_envio INTEGER PRIMARY KEY, fecha TEXT NOT NULL, zona TEXT NOT NULL,
 operador TEXT NOT NULL, ingreso_centavos INTEGER NOT NULL CHECK(ingreso_centavos>=0),
 costo_centavos INTEGER NOT NULL CHECK(costo_centavos>=0),
 estado TEXT NOT NULL CHECK(estado IN ('Entregado','Cancelado'))
);
