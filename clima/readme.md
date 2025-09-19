# 🎣 ¿Se puede pescar?

## 📌 Descripción del problema
En muchas ocasiones los pescadores se preguntan si las condiciones climáticas y del agua permiten realizar la actividad de pesca de forma segura o cercana.  
Este sistema busca dar una respuesta **rápida, clara y visual** a esa duda.

---

## 🔧 Solución implementada
Se creó una aplicación de escritorio con **Python y Tkinter** que permite:

- Seleccionar el **clima actual**:  
  - ☀️ Soleado  
  - ☁️ Nublado  
  - 🌧️ Lluvioso  
- Indicar si existe **corriente en el agua** (🌊).  
- Presionar el botón **"Verificar 🎣"** para obtener el resultado.  

El programa aplica las siguientes **reglas**:

| Clima      | Corriente | Resultado                  |
|------------|-----------|----------------------------|
| Soleado    | Sí        | ✅ Se puede pescar cerca   |
| Soleado    | No        | ✅ Se puede pescar         |
| Nublado    | Sí        | ❌ No se puede pescar      |
| Nublado    | No        | ✅ Se puede pescar cerca   |
| Lluvioso   | Sí        | ❌ No se puede pescar      |
| Lluvioso   | No        | ✅ Se puede pescar cerca   |

Además:
- Los botones de clima cambian de color al seleccionarse.  
- El resultado aparece con un **retraso de 2 segundos** para simular un cálculo.  

---

## 💻 Instrucciones de uso

1. Instala **Python 3.x** en tu sistema (Tkinter viene incluido por defecto).  
2. Guarda el código en un archivo llamado: index.py
3. Ejecuta el index.py

4. Interactúa con la ventana:

Selecciona el clima.

Marca si hay corriente o no.

Haz clic en "Verificar 🎣".

Espera el resultado en pantalla.

▶️ Ejemplos

☀️ Soleado + 🌊 Corriente:
→ ✅ Se puede pescar cerca

🌧️ Lluvioso + 🌊 Corriente:
→ ❌ No se puede pescar

⚙️ Requisitos

Python 3.x

Librería estándar tkinter
