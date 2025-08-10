-- Usar la base de datos comentarios_db
\c comentarios_db;

-- Crear tabla lotes
CREATE TABLE IF NOT EXISTS lotes (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    descripcion TEXT,
    cantidad_piezas INTEGER NOT NULL CHECK (cantidad_piezas > 0),
    precio_lote DECIMAL(10,2) NOT NULL CHECK (precio_lote >= 0),
    categoria VARCHAR(100),
    estado VARCHAR(20) CHECK (estado IN ('DISPONIBLE', 'VENDIDO', 'RESERVADO', 'ELIMINADO')) DEFAULT 'DISPONIBLE',
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    revendedor_email VARCHAR(255) NOT NULL,
    FOREIGN KEY (revendedor_email) REFERENCES usuarios(email) ON DELETE CASCADE
);

-- Crear tabla inventario_revendedor
CREATE TABLE IF NOT EXISTS inventario_revendedor (
    id SERIAL PRIMARY KEY,
    revendedor_email VARCHAR(255) NOT NULL,
    lote_id INTEGER NOT NULL,
    cantidad_disponible INTEGER NOT NULL CHECK (cantidad_disponible >= 0),
    precio_venta DECIMAL(10,2) NOT NULL CHECK (precio_venta >= 0),
    fecha_ingreso TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_actualizacion TIMESTAMP NULL,
    FOREIGN KEY (revendedor_email) REFERENCES usuarios(email) ON DELETE CASCADE,
    FOREIGN KEY (lote_id) REFERENCES lotes(id) ON DELETE CASCADE
);

-- Crear tabla pedidos_revendedor
CREATE TABLE IF NOT EXISTS pedidos_revendedor (
    id SERIAL PRIMARY KEY,
    revendedor_email VARCHAR(255) NOT NULL,
    lote_id INTEGER NOT NULL,
    cantidad_solicitada INTEGER NOT NULL CHECK (cantidad_solicitada > 0),
    precio_total DECIMAL(10,2) NOT NULL CHECK (precio_total >= 0),
    estado VARCHAR(20) CHECK (estado IN ('PENDIENTE', 'APROBADO', 'EN_PROCESO', 'ENVIADO', 'ENTREGADO', 'CANCELADO')) DEFAULT 'PENDIENTE',
    fecha_pedido TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_actualizacion TIMESTAMP NULL,
    FOREIGN KEY (revendedor_email) REFERENCES usuarios(email) ON DELETE CASCADE,
    FOREIGN KEY (lote_id) REFERENCES lotes(id) ON DELETE CASCADE
);

-- Crear tabla ventas_revendedor
CREATE TABLE IF NOT EXISTS ventas_revendedor (
    id SERIAL PRIMARY KEY,
    revendedor_email VARCHAR(255) NOT NULL,
    lote_id INTEGER NOT NULL,
    cantidad_vendida INTEGER NOT NULL CHECK (cantidad_vendida > 0),
    precio_unitario DECIMAL(10,2) NOT NULL CHECK (precio_unitario >= 0),
    precio_total DECIMAL(10,2) NOT NULL CHECK (precio_total >= 0),
    fecha_venta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (revendedor_email) REFERENCES usuarios(email) ON DELETE CASCADE,
    FOREIGN KEY (lote_id) REFERENCES lotes(id) ON DELETE CASCADE
);

-- Insertar lotes de ejemplo
INSERT INTO lotes (nombre, descripcion, cantidad_piezas, precio_lote, categoria, revendedor_email) VALUES
('Lote de Camisetas Básicas', 'Lote de 100 camisetas básicas de algodón, tallas S, M, L', 100, 299.99, 'Ropa', 'revendedor1@tienda.com'),
('Lote de Jeans Usados', 'Lote de 50 jeans usados en buen estado, diferentes tallas', 50, 199.99, 'Ropa', 'revendedor1@tienda.com'),
('Lote de Zapatos Deportivos', 'Lote de 30 pares de zapatos deportivos, varios modelos', 30, 399.99, 'Calzado', 'revendedor1@tienda.com'),
('Lote de Ropa Infantil', 'Lote de 80 piezas de ropa infantil, edades 2-8 años', 80, 149.99, 'Ropa Infantil', 'donador1@tienda.com'),
('Lote de Accesorios', 'Lote de 200 accesorios: cinturones, carteras, gorras', 200, 99.99, 'Accesorios', 'vendedor1@tienda.com');

-- Insertar inventario de ejemplo
INSERT INTO inventario_revendedor (revendedor_email, lote_id, cantidad_disponible, precio_venta) VALUES
('revendedor1@tienda.com', 1, 50, 5.99),
('revendedor1@tienda.com', 2, 25, 8.99),
('revendedor1@tienda.com', 3, 15, 19.99),
('revendedor1@tienda.com', 4, 40, 3.99),
('revendedor1@tienda.com', 5, 100, 2.99);

-- Insertar pedidos de ejemplo
INSERT INTO pedidos_revendedor (revendedor_email, lote_id, cantidad_solicitada, precio_total, estado) VALUES
('revendedor1@tienda.com', 1, 100, 299.99, 'ENTREGADO'),
('revendedor1@tienda.com', 2, 50, 199.99, 'ENVIADO'),
('revendedor1@tienda.com', 3, 30, 399.99, 'PENDIENTE'),
('revendedor1@tienda.com', 4, 80, 149.99, 'APROBADO'),
('revendedor1@tienda.com', 5, 200, 99.99, 'EN_PROCESO');

-- Insertar ventas de ejemplo
INSERT INTO ventas_revendedor (revendedor_email, lote_id, cantidad_vendida, precio_unitario, precio_total) VALUES
('revendedor1@tienda.com', 1, 20, 5.99, 119.80),
('revendedor1@tienda.com', 2, 10, 8.99, 89.90),
('revendedor1@tienda.com', 3, 5, 19.99, 99.95),
('revendedor1@tienda.com', 4, 15, 3.99, 59.85),
('revendedor1@tienda.com', 5, 50, 2.99, 149.50); 