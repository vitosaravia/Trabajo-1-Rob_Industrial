# Trabajo 1 — Introducción a la Robótica Industrial

Visualizador en 2D de un **brazo robótico de 6 articulaciones (6-DoF)**.  
El **puntero del mouse** funciona como **target** y, mediante la **matriz Jacobiana** (cinemática inversa diferencial), el efector final se mueve hacia ese punto en tiempo real.

---

## 🧭 Descripción

- Ventana gráfica donde se dibuja el brazo y sus juntas.
- **Target = posición del mouse** (se muestra en verde).
- **Efector final** (se muestra en azul) se actualiza en cada frame.
- El movimiento se calcula con **cinemática inversa** usando la **Jacobiana**.

---

## 📦 Requisitos

En el repositorio se encuentra el archivo **`requirements.txt`** con todos los paquetes necesarios.

## ▶️ Ejecución

Una vez instaladas las dependencias, ejecutar:

python3.X front.py

(python3.12)
# Trabajo-1-Rob_Industrial
