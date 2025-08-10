
-- Conectarse a la base de datos (hacerlo manualmente en psql antes de correr el script)
-- \c comentarios_db;


DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'rol_usuario') THEN
        CREATE TYPE rol_usuario AS ENUM ('VENDEDOR', 'COMPRADOR', 'REVENDEDOR', 'DONADOR', 'ADMIN');
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'estado_usuario') THEN
        CREATE TYPE estado_usuario AS ENUM ('ACTIVO', 'INACTIVO', 'SUSPENDIDO');
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'estado_compra') THEN
        CREATE TYPE estado_compra AS ENUM ('PENDIENTE', 'CONFIRMADO', 'ENVIADO', 'ENTREGADO', 'CANCELADO');
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'estado_publicacion_historial') THEN
        CREATE TYPE estado_publicacion_historial AS ENUM ('ACTIVA', 'VENDIDA', 'CANCELADA', 'PAUSA');
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'genero_usuario') THEN
        CREATE TYPE genero_usuario AS ENUM ('MASCULINO', 'FEMENINO', 'OTRO');
    END IF;
END$$;


CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    nombre VARCHAR(255) NOT NULL,
    rol rol_usuario NOT NULL,
    telefono VARCHAR(20),
    direccion TEXT,
    estado estado_usuario DEFAULT 'ACTIVO',
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS historial_compras (
    id SERIAL PRIMARY KEY,
    usuario_email VARCHAR(255) NOT NULL,
    producto_id INTEGER,
    cantidad INTEGER NOT NULL,
    precio_unitario DECIMAL(10,2) NOT NULL,
    precio_total DECIMAL(10,2) NOT NULL,
    fecha_compra TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    estado estado_compra DEFAULT 'PENDIENTE',
    FOREIGN KEY (usuario_email) REFERENCES usuarios(email) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS historial_publicaciones (
    id SERIAL PRIMARY KEY,
    usuario_email VARCHAR(255) NOT NULL,
    titulo VARCHAR(255) NOT NULL,
    descripcion TEXT,
    precio DECIMAL(10,2),
    categoria VARCHAR(100),
    estado estado_publicacion_historial DEFAULT 'ACTIVA',
    fecha_publicacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_actualizacion TIMESTAMP NULL,
    FOREIGN KEY (usuario_email) REFERENCES usuarios(email) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS perfil_usuarios (
    id SERIAL PRIMARY KEY,
    usuario_email VARCHAR(255) NOT NULL UNIQUE,
    fecha_nacimiento DATE,
    genero genero_usuario,
    ciudad VARCHAR(100),
    pais VARCHAR(100),
    biografia TEXT,
    avatar_url VARCHAR(500),
    preferencias JSONB,
    fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_email) REFERENCES usuarios(email) ON DELETE CASCADE
);

-- =============================================================================
-- MÓDULO: COMENTARIOS
-- =============================================================================

CREATE TABLE IF NOT EXISTS comentarios (
    id SERIAL PRIMARY KEY,
    texto TEXT NOT NULL,
    usuario_email VARCHAR(255) NOT NULL,
    calificacion INT NOT NULL CHECK (calificacion BETWEEN 1 AND 5),
    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =============================================================================
-- MÓDULO: PRODUCTOS
-- =============================================================================

CREATE TABLE IF NOT EXISTS productos (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    descripcion TEXT,
    precio DECIMAL(10,2) NOT NULL CHECK (precio >= 0),
    categoria VARCHAR(100),
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =============================================================================
-- MÓDULO: ADMINISTRACIÓN (Traducido de MySQL)
-- =============================================================================

-- Crear tipos ENUM para Administración
DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'estado_publicacion_admin') THEN
        CREATE TYPE estado_publicacion_admin AS ENUM('pendiente', 'aprobada', 'rechazada', 'eliminada');
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'periodo_estadistica') THEN
        CREATE TYPE periodo_estadistica AS ENUM('diario', 'semanal', 'mensual', 'anual');
    END IF;
END$$;

CREATE TABLE IF NOT EXISTS publicaciones (
    id SERIAL PRIMARY KEY,
    titulo VARCHAR(255) NOT NULL,
    descripcion TEXT,
    usuario_id INT NOT NULL,
    categoria VARCHAR(100),
    precio DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    estado estado_publicacion_admin DEFAULT 'pendiente',
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_moderacion TIMESTAMP NULL,
    moderador_id INT NULL,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    FOREIGN KEY (moderador_id) REFERENCES usuarios(id)
);

CREATE TABLE IF NOT EXISTS categorias (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT,
    activa BOOLEAN DEFAULT TRUE,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    padre_id INT NULL,
    FOREIGN KEY (padre_id) REFERENCES categorias(id)
);

CREATE TABLE IF NOT EXISTS estadisticas (
    id SERIAL PRIMARY KEY,
    tipo VARCHAR(50) NOT NULL,
    valor DECIMAL(15,2) NOT NULL,
    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    periodo periodo_estadistica NOT NULL,
    descripcion TEXT
);

-- =============================================================================
-- MÓDULO: REVENTA
-- =============================================================================

-- Crear tipos ENUM para Reventa
DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'estado_lote') THEN
        CREATE TYPE estado_lote AS ENUM ('DISPONIBLE', 'VENDIDO', 'RESERVADO', 'ELIMINADO');
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'estado_pedido_revendedor') THEN
        CREATE TYPE estado_pedido_revendedor AS ENUM ('PENDIENTE', 'APROBADO', 'EN_PROCESO', 'ENVIADO', 'ENTREGADO', 'CANCELADO');
    END IF;
END$$;


CREATE TABLE IF NOT EXISTS lotes (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(255) NOT NULL,
    descripcion TEXT,
    cantidad_piezas INTEGER NOT NULL CHECK (cantidad_piezas > 0),
    precio_lote DECIMAL(10,2) NOT NULL CHECK (precio_lote >= 0),
    categoria VARCHAR(100),
    estado estado_lote DEFAULT 'DISPONIBLE',
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    revendedor_email VARCHAR(255) NOT NULL,
    FOREIGN KEY (revendedor_email) REFERENCES usuarios(email) ON DELETE CASCADE
);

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

CREATE TABLE IF NOT EXISTS pedidos_revendedor (
    id SERIAL PRIMARY KEY,
    revendedor_email VARCHAR(255) NOT NULL,
    lote_id INTEGER NOT NULL,
    cantidad_solicitada INTEGER NOT NULL CHECK (cantidad_solicitada > 0),
    precio_total DECIMAL(10,2) NOT NULL CHECK (precio_total >= 0),
    estado estado_pedido_revendedor DEFAULT 'PENDIENTE',
    fecha_pedido TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_actualizacion TIMESTAMP NULL,
    FOREIGN KEY (revendedor_email) REFERENCES usuarios(email) ON DELETE CASCADE,
    FOREIGN KEY (lote_id) REFERENCES lotes(id) ON DELETE CASCADE
);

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


-- =============================================================================
-- INSERCIÓN DE DATOS DE EJEMPLO
-- =============================================================================

-- Insertar usuarios
INSERT INTO usuarios (email, password_hash, nombre, rol, telefono, direccion) VALUES
('admin@tienda.com', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'Administrador', 'ADMIN', '3001234567', 'Calle 123, Ciudad'),
('vendedor1@tienda.com', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'Juan Vendedor', 'VENDEDOR', '3001234568', 'Calle 456, Ciudad'),
('comprador1@tienda.com', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'María Compradora', 'COMPRADOR', '3001234569', 'Calle 789, Ciudad'),
('revendedor1@tienda.com', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'Carlos Revendedor', 'REVENDEDOR', '3001234570', 'Calle 321, Ciudad'),
('donador1@tienda.com', 'a665a45920422f9d417e4867efdc4fb8a04a1f3fff1fa07e998e86f7f7a27ae3', 'Ana Donadora', 'DONADOR', '3001234571', 'Calle 654, Ciudad');

-- Insertar productos
INSERT INTO productos (nombre, descripcion, precio, categoria) VALUES
('Laptop HP Pavilion', 'Laptop de 15 pulgadas con procesador Intel i5', 899.99, 'Electrónicos'),
('Mouse Inalámbrico', 'Mouse óptico inalámbrico con sensor de alta precisión', 29.99, 'Accesorios'),
('Teclado Mecánico', 'Teclado mecánico RGB con switches Cherry MX', 129.99, 'Accesorios');

-- Insertar lotes
INSERT INTO lotes (nombre, descripcion, cantidad_piezas, precio_lote, categoria, revendedor_email) VALUES
('Lote de Camisetas Básicas', 'Lote de 100 camisetas de algodón', 100, 299.99, 'Ropa', 'revendedor1@tienda.com'),
('Lote de Zapatos Deportivos', 'Lote de 30 pares de zapatos', 30, 399.99, 'Calzado', 'revendedor1@tienda.com');

-- Insertar categorias
INSERT INTO categorias (nombre, descripcion) VALUES
('Ropa de Hombre', 'Categoría para ropa masculina'),
('Ropa de Mujer', 'Categoría para ropa femenina');

-- Insertar publicaciones (nótese que usuario_id corresponde al ID en la tabla usuarios)
INSERT INTO publicaciones (titulo, descripcion, usuario_id, categoria, precio, estado) VALUES
('Camisa de vestir', 'Camisa formal para hombre', 2, 'Ropa de Hombre', 25.00, 'aprobada'),
('Vestido de fiesta', 'Vestido elegante para eventos', 2, 'Ropa de Mujer', 45.00, 'pendiente');

-- Insertar estadisticas
INSERT INTO estadisticas (tipo, valor, periodo, descripcion) VALUES
('ventas_diarias', 1250.50, 'diario', 'Ventas del día'),
('usuarios_nuevos', 15, 'semanal', 'Usuarios registrados esta semana');

-- =============================================================================
-- FIN DEL SCRIPT
-- =============================================================================


