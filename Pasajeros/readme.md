# 🚌 Servitransporte

## 📌 Descripción
Este programa simula un recorrido en bus, controlando el número de pasajeros que suben en cada estación.  
El sistema diferencia entre **pasajeros normales** y **preferenciales**, respetando reglas de ocupación:

- Los **normales** no pueden usar asientos preferenciales.  
- Los **preferenciales** pueden ocupar cualquier espacio si no hay asientos libres.  

Además, muestra gráficamente las estaciones recorridas y genera un **resumen final** del viaje.

---

## 🔧 Cómo funciona
1. Al iniciar, se selecciona:  
   - El **tipo de bus** (Pequeño o Grande, con distinta capacidad).  
   - La **ruta** (con un número fijo de estaciones).  
2. En cada estación, se ingresan pasajeros normales y preferenciales que desean subir.  
3. El sistema valida si caben según las reglas de ocupación y actualiza:  
   - Espacios disponibles.  
   - Historial por estación.  
   - Gráfico de estaciones (círculos que cambian de color: gris → no procesada, verde → con subidas, amarillo → cuando el bus se llenó).  
4. Al terminar el recorrido o llenarse el bus, se muestra un **resumen final** con:  
   - Totales de asientos ocupados.  
   - Estación donde se llenó (si aplica).  
   - Estadísticas de la estación con más y menos subidas.  

---

## 💻 Uso
1. Guarda el archivo como index.py.  
2. Ejecuta el archivo: index.py
3. Selecciona bus y ruta, y comienza el recorrido.
4. Ingresa pasajeros en cada estación y observa los resultados en tiempo real.

⚙️ Requisitos

Python 3.x

Librería estándar tkinter (incluida en la mayoría de instalaciones de Python).