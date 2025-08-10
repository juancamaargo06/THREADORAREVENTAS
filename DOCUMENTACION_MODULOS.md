# 📚 Documentación de Módulos - Sistema de Gestión

## 🏗️ **Arquitectura General**

El sistema está compuesto por **5 módulos principales**, cada uno siguiendo el patrón **MVC** con:
- **DTO**: Data Transfer Objects
- **DAO**: Data Access Objects  
- **Service**: Lógica de negocio y endpoints REST
- **Observer**: Patrón para notificaciones
- **Factory**: Patrón para creación de objetos

---

## 📋 **1. Módulo de Comentarios** ✅

### **Funcionalidades:**
- Crear, leer, actualizar y eliminar comentarios
- Sistema de calificaciones (1-5 estrellas)
- Notificaciones automáticas para comentarios negativos

### **Endpoints:**
```
POST   /comentarios/          # Crear comentario
GET    /comentarios/          # Obtener todos los comentarios
GET    /comentarios/{id}      # Obtener comentario por ID
PUT    /comentarios/{id}      # Actualizar comentario
DELETE /comentarios/{id}      # Eliminar comentario
```

### **Estructura:**
```
modulos/comentarios/
├── acceso_datos/
│   ├── comentario_dto.py
│   ├── comentario_dao.py
│   └── get_factory.py
├── logica/
│   └── comentario_service.py
├── notificaciones/
│   ├── observador.py
│   └── sujeto.py
└── configuracion/
    ├── ScriptMysql.sql
    └── ScriptPostgress.sql
```

---

## 🛍️ **2. Módulo de Productos** ✅

### **Funcionalidades:**
- Gestión completa de productos (CRUD)
- Categorización de productos
- Sistema de precios
- Notificaciones automáticas

### **Endpoints:**
```
POST   /productos/            # Crear producto
GET    /productos/            # Obtener todos los productos
GET    /productos/{id}        # Obtener producto por ID
PUT    /productos/{id}        # Actualizar producto
DELETE /productos/{id}        # Eliminar producto
```

### **Estructura:**
```
modulos/productos/
├── acceso_datos/
│   ├── producto_dto.py
│   ├── producto_dao.py
│   └── get_factory.py
├── logica/
│   └── producto_service.py
├── notificaciones/
│   ├── observador.py
│   └── sujeto.py
└── configuracion/
    ├── ScriptMysql.sql
    └── ScriptPostgress.sql
```

---

## 👥 **3. Módulo de Administración (BackOffice)** ✅

### **Funcionalidades:**
- **Gestión de usuarios** con roles (Admin, Vendedor, Comprador, Re-vendedor, Donador)
- **Moderación de publicaciones** (Aprobar/Rechazar)
- **Gestión de categorías** y filtros
- **Dashboard de estadísticas** (ventas, donaciones, usuarios, etc.)

### **Endpoints:**

#### **Usuarios:**
```
POST   /admin/usuarios/                    # Crear usuario
GET    /admin/usuarios/                    # Obtener todos los usuarios
GET    /admin/usuarios/{id}                # Obtener usuario por ID
PUT    /admin/usuarios/{id}                # Actualizar usuario
DELETE /admin/usuarios/{id}                # Eliminar usuario
```

#### **Publicaciones:**
```
POST   /admin/publicaciones/               # Crear publicación
GET    /admin/publicaciones/               # Obtener todas las publicaciones
GET    /admin/publicaciones/{id}           # Obtener publicación por ID
PUT    /admin/publicaciones/{id}/moderar   # Moderar publicación
DELETE /admin/publicaciones/{id}           # Eliminar publicación
```

#### **Categorías:**
```
POST   /admin/categorias/                  # Crear categoría
GET    /admin/categorias/                  # Obtener todas las categorías
PUT    /admin/categorias/{id}              # Actualizar categoría
DELETE /admin/categorias/{id}              # Eliminar categoría
```

#### **Estadísticas:**
```
POST   /admin/estadisticas/                # Crear estadística
GET    /admin/estadisticas/tipo/{tipo}     # Obtener estadísticas por tipo
GET    /admin/estadisticas/periodo/{periodo} # Obtener estadísticas por período
GET    /admin/dashboard/                    # Dashboard con resumen
```

### **Estructura:**
```
modulos/administracion/
├── acceso_datos/
│   ├── administracion_dto.py
│   ├── administracion_dao.py
│   └── get_factory.py
├── logica/
│   └── administracion_service.py
├── notificaciones/
│   ├── observador.py
│   └── sujeto.py
└── configuracion/
    └── ScriptMysql.sql
```

---

## 👤 **4. Módulo de Gestión de Usuarios** ✅

### **Funcionalidades:**
- **Registro/Login** de usuarios con autenticación
- **Roles**: Vendedor, Comprador, Re-vendedor, Donador, Admin
- **Perfil de usuario** (datos personales, historial)
- **Historial de compras** y publicaciones
- **Gestión de contraseñas** con encriptación SHA-256

### **Endpoints:**

#### **Autenticación:**
```
POST   /usuarios/registro                   # Registrar nuevo usuario
POST   /usuarios/login                      # Iniciar sesión
```

#### **Gestión de Usuarios:**
```
GET    /usuarios/                           # Obtener todos los usuarios
GET    /usuarios/{email}                    # Obtener usuario por email
PUT    /usuarios/{email}                    # Actualizar usuario
DELETE /usuarios/{email}                    # Eliminar usuario
POST   /usuarios/{email}/cambiar-password   # Cambiar contraseña
```

#### **Perfiles:**
```
GET    /usuarios/{email}/perfil             # Obtener perfil completo
```

#### **Historial:**
```
GET    /usuarios/{email}/historial-compras      # Historial de compras
GET    /usuarios/{email}/historial-publicaciones # Historial de publicaciones
```

### **Estructura:**
```
modulos/usuarios/
├── acceso_datos/
│   ├── usuario_dto.py
│   ├── usuario_dao.py
│   └── get_factory.py
├── logica/
│   └── usuario_service.py
├── notificaciones/
│   ├── observador.py
│   └── sujeto.py
└── configuracion/
    ├── ScriptMysql.sql
    └── ScriptPostgress.sql
```

### **Características Especiales:**
- **Autenticación segura**: Hash SHA-256 para contraseñas
- **Roles de usuario**: VENDEDOR, COMPRADOR, REVENDEDOR, DONADOR, ADMIN
- **Estados de usuario**: ACTIVO, INACTIVO, SUSPENDIDO
- **Historiales integrados**: Compras y publicaciones por usuario
- **Perfiles extendidos**: Datos personales y preferencias

### **Archivos de Prueba:**
- `usuarios_rest_client.http` - Pruebas HTTP para todos los endpoints

---

## 📦 **5. Módulo de Reventa** ✅

### **Funcionalidades:**
- **Gestión completa de lotes** (crear, listar, actualizar, eliminar)
- **Compra de cajas/lotes** de ropa
- **Gestión de inventario** de lotes para revendedores
- **Seguimiento de pedidos** con estados
- **Sistema de ventas** para revendedores
- **Estadísticas de revendedor**

### **Endpoints:**

#### **Lotes:**
```
POST   /reventa/lotes                       # Crear nuevo lote
GET    /reventa/lotes                       # Obtener todos los lotes
GET    /reventa/lotes/{id}                  # Obtener lote por ID
PUT    /reventa/lotes/{id}                  # Actualizar lote
DELETE /reventa/lotes/{id}                  # Eliminar lote
```

#### **Inventario de Revendedores:**
```
POST   /reventa/inventario                  # Agregar item al inventario
GET    /reventa/inventario/{revendedor_email} # Ver inventario del revendedor
PUT    /reventa/inventario/{id}             # Actualizar inventario
```

#### **Pedidos:**
```
POST   /reventa/pedidos                     # Crear pedido
GET    /reventa/pedidos/{revendedor_email}  # Ver pedidos del revendedor
PUT    /reventa/pedidos/{id}/estado         # Actualizar estado del pedido
```

#### **Ventas:**
```
POST   /reventa/ventas                      # Registrar venta
GET    /reventa/ventas/{revendedor_email}   # Ver ventas del revendedor
```

#### **Estadísticas:**
```
GET    /reventa/estadisticas/{revendedor_email} # Estadísticas del revendedor
```

### **Estructura:**
```
modulos/reventa/
├── acceso_datos/
│   ├── reventa_dto.py
│   ├── reventa_dao.py
│   └── get_factory.py
├── logica/
│   └── reventa_service.py
├── notificaciones/
│   ├── observador.py
│   └── sujeto.py
└── configuracion/
    ├── ScriptMysql.sql
    └── ScriptPostgress.sql
```

### **Características Especiales:**
- **Estados de lotes**: DISPONIBLE, VENDIDO, RESERVADO, ELIMINADO
- **Estados de pedidos**: PENDIENTE, APROBADO, EN_PROCESO, ENVIADO, ENTREGADO, CANCELADO
- **Gestión de inventario**: Cantidad disponible y precio de venta
- **Sistema de notificaciones**: Para lotes, inventario, pedidos y ventas
- **Estadísticas integradas**: Total inventario, pedidos, ventas y promedios

### **Archivos de Prueba:**
- `reventa_rest_client.http` - Pruebas HTTP para todos los endpoints

---

## 🔧 **Configuración y Uso**

### **1. Instalar Dependencias:**
```bash
pip install fastapi uvicorn mysql-connector-python
```

### **2. Configurar Base de Datos:**
```bash
# MySQL
mysql -u usuario -p comentarios_db < modulos/comentarios/configuracion/ScriptMysql.sql
mysql -u usuario -p comentarios_db < modulos/productos/configuracion/ScriptMysql.sql
mysql -u usuario -p comentarios_db < modulos/administracion/configuracion/ScriptMysql.sql
mysql -u usuario -p comentarios_db < modulos/usuarios/configuracion/ScriptMysql.sql
mysql -u usuario -p comentarios_db < modulos/reventa/configuracion/ScriptMysql.sql

# PostgreSQL
psql -U usuario -d comentarios_db -f modulos/comentarios/configuracion/ScriptPostgress.sql
psql -U usuario -d comentarios_db -f modulos/productos/configuracion/ScriptPostgress.sql
psql -U usuario -d comentarios_db -f modulos/administracion/configuracion/ScriptPostgress.sql
psql -U usuario -d comentarios_db -f modulos/usuarios/configuracion/ScriptPostgress.sql
psql -U usuario -d comentarios_db -f modulos/reventa/configuracion/ScriptPostgress.sql
```

### **3. Ejecutar Servidor:**
```bash
python gateway/main.py
```

### **4. Acceder a la API:**
- **Documentación Swagger:** http://localhost:8000/docs
- **API Base:** http://localhost:8000

---

## 📊 **Patrones de Diseño Implementados**

### **1. MVC (Model-View-Controller):**
- **Model**: DTOs y DAOs
- **View**: Frontends (Web, Consola, Escritorio)
- **Controller**: Services con endpoints REST

### **2. Factory Pattern:**
- Centraliza la creación de objetos DAO
- Permite cambiar implementaciones fácilmente

### **3. Observer Pattern:**
- Notificaciones automáticas
- Desacoplamiento de lógica de notificación

### **4. DAO Pattern:**
- Abstracción del acceso a datos
- Separación de lógica de negocio y persistencia

---

## 🚀 **Frontends Disponibles**

### **1. Web (HTML/CSS/JavaScript):**
- Interfaz moderna y responsiva
- Gestión de comentarios y productos
- Navegación por pestañas

### **2. Consola (Python):**
- Interfaz de línea de comandos
- Menús interactivos
- Gestión completa de todos los módulos

### **3. Escritorio (Tkinter):**
- Interfaz gráfica nativa
- Tablas con datos
- Operaciones CRUD completas

---

## 📈 **Próximos Pasos**

1. ✅ **Completar implementación** de servicios faltantes
2. **Agregar autenticación JWT** para usuarios
3. **Implementar validaciones** de datos
4. **Agregar tests unitarios**
5. **Optimizar consultas** de base de datos
6. **Implementar cache** para mejor rendimiento
7. **Integrar frontends** con los nuevos módulos
8. **Agregar documentación** de API más detallada

---

## 📞 **Soporte**

Para dudas o problemas:
- Revisar logs en `modulos/*/logs/`
- Verificar configuración de base de datos
- Consultar documentación de FastAPI 