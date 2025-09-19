# 🚇 Torniquete Inteligente – Propuesta de Solución para Transcaribe

## 📌 Contexto y Problema
En el sistema de transporte público **Transcaribe**, los torniquetes se desbloquean mediante **tarjetas recargables por contacto**.  
Durante la operación, se identificó un problema crítico:

- Al pasar la tarjeta con saldo suficiente, el torniquete se desbloquea, pero el **procesamiento de pago puede ser lento**.  
- Los usuarios **no siempre saben si el pago fue procesado**, por lo que tienden a **pasar la tarjeta nuevamente**.  
- Esto puede generar **doble cobro accidental**, afectando la experiencia del usuario y la confianza en el sistema.

⚠️ Este problema genera inconvenientes económicos y de percepción de confiabilidad.

---

## ✅ Propuesta de Solución
Se desarrolló un sistema que garantiza que:

1. **Mientras el torniquete esté abierto**, **no se recibirá un nuevo pago**.  
2. Una vez que el usuario haya **cruzado**, el torniquete se cierra y queda listo para un **nuevo pago**.  

De esta forma, cada pago corresponde **exactamente a un cruce**, eliminando el riesgo de cobros dobles.

---

## 🛠️ Funcionalidad de la Aplicación
La aplicación simula el comportamiento de torniquetes inteligentes usando **Python y Tkinter**:

- **Interfaz dinámica** con animación del torniquete y del usuario cruzando.  
- **Control de pagos**: impide pagar dos veces sin cruzar.  
- **Gestión de tarjetas**: crear, eliminar y recargar tarjetas.  
- **Historial detallado** de eventos: pagos, cruces, recargas y ajustes.  
- **Opciones configurables**: ajustar tarifa y reiniciar sistema.

---

## ⚙️ Uso del Sistema
1. **Seleccionar tarjeta** en el menú desplegable.  
2. **Pasar tarjeta 💳**:  
   - Descuenta tarifa y abre el torniquete si hay saldo.  
   - Muestra alerta si el saldo es insuficiente.  
3. **Cruzar 🚶**:  
   - Anima el cruce.  
   - Cierra el torniquete automáticamente.  

---

## 📊 Beneficios
- Evita **cobros dobles accidentales**.  
- Brinda **claridad y transparencia al usuario**.  
- Mejora la **experiencia de uso en Transcaribe**.  
- Simula un **torniquete confiable e inteligente**.

---

## 🚀 Requisitos y Ejecución
- Python 3.x  
- Tkinter (incluido en la mayoría de instalaciones de Python)


