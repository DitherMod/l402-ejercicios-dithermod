# Evaluación 4.2: Desarrollo de Software para Hardware

**Estudiante:** A. Cortés 

## Etapa 1: Personalización de Interfaz

Este repositorio contiene la primera etapa de la Evaluación 4.2. El sistema recibe las coordenadas X e Y emitidas por los sensores de un dispositivo móvil mediante un socket TCP. Utilizando Flask, los datos se procesan y se muestran en un dashboard web en tiempo real.

### Requerimientos Cumplidos
* **Expansión de Matriz:** Se evolucionó la propuesta inicial (2x2) a una matriz operativa de 4x4 (16 zonas de detección).
* **Restricciones Técnicas:**
  * Uso exclusivo de selectores `#id` en la hoja de estilos CSS.
  * Cero implementación de JavaScript (`<script>`). 
  * Toda la lógica dinámica se resuelve del lado del servidor inyectando código Jinja directamente en el atributo `background-color` de cada celda.

## Vista de la Aplicación

![Vista Matriz 4x4](capturas/vista-final.png)