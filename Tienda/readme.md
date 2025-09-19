# 🛒 Tienda AquaByte

## 📌 Descripción
Este sistema es una aplicación de escritorio hecha en **Python con Tkinter** que simula la gestión de una tienda.  
Permite a **administradores** y **cajeros** realizar operaciones de ventas, manejar clientes, administrar productos y consultar reportes de ventas.  

El programa incluye un sistema de **login con roles**:
- 👤 **Admin** → Puede gestionar cajeros, productos y consultar ventas.  
- 👨‍💼 **Cajero** → Puede realizar ventas a clientes.  

---

## 🔧 Funcionalidades principales

### 👤 Login y roles
- Acceso con usuario y clave.  
- Roles: `admin` o `cajero`.  
- Mensaje de bienvenida al iniciar sesión.  

### 🧑‍💼 Gestión de cajeros (solo admin)
- Crear, modificar y eliminar cajeros.  
- Cada cajero tiene un **descuento asociado**.  
- El administrador principal no se puede eliminar.  

### 📦 Gestión de productos (solo admin)
- Agregar nuevos productos con código, nombre y precio.  
- Modificar productos existentes.  
- Eliminar productos del catálogo.  

### 💳 Ventas
- Registro de clientes (nuevos o recurrentes).  
- Carrito de compras con múltiples productos.  
- Cálculo automático de **descuento según el cajero**.  
- Métodos de pago: **efectivo** o **tarjeta**.  
  - Tarjeta permite recargar saldo en caso de insuficiencia.  
- Emisión de **factura detallada**.  
- Registro de todas las ventas realizadas.  

### 📊 Consulta de ventas (solo admin)
- Listado de ventas por cajero.  
- Muestra fecha, hora y total de cada venta.  
- Cálculo del total vendido.  

---

## 💻 Uso del sistema

1. Guardar el archivo como `index.py`.  
2. Ejecutar el archivo index.py
3. Iniciar sesión:

Usuario admin → clave 1234.

Usuario cj001 (Pedro López) → clave 0000.

Navegar por el menú según el rol.
--------------------------------------------

▶️ Ejemplo de flujo de venta

Inicia sesión un cajero.

Selecciona "Nueva Venta".

Ingresa el ID de un cliente:

Si no existe, se registra con nombre.

Agrega productos usando sus códigos (P001, P002, etc.).

Se calcula el total + descuento.

El cliente elige método de pago (efectivo o tarjeta).

Se emite factura y se guarda la venta.
--------------------------------------------

⚙️ Requisitos

Python 3.x

Librería estándar tkinter (ya incluida en la mayoría de instalaciones de Python).
----------------------------------------------

📂 Datos de prueba

Usuarios por defecto:

admin → clave 1234 (rol admin, 10% de descuento).

cj001 → clave 0000 (rol cajero, 5% de descuento).

Productos iniciales:

P001 → Manzana ($1000)

P002 → Pan ($1500)

P003 → Leche ($3000)

P004 → Huevos ($1200)