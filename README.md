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

## Etapa 2: Integración de Vistas y Sistema de Pestañas
Para la Etapa 2, se optó por la **Creatividad Personal** (Opción B de la pauta), desarrollando dos vistas adicionales conectadas mediante un menú de enrutamiento en el backend de Flask.

### Vistas Integradas:
1. **Matriz Principal (`/`):** La representación espacial original expandida a 4x4.
2. **Vista de Barras Dinámicas (`/vista-dos`):** Un gráfico que calcula su porcentaje de llenado horizontal en tiempo real basado en la magnitud (valor absoluto) de X e Y mediante cálculos en Jinja.
3. **Monitor de Cuadrantes (`/vista-tres`):** Un panel de alerta de estado sólido que cambia su color principal y el texto de advertencia dependiendo del cuadrante espacial (Q1, Q2, Q3, Q4) en el que se posicione el sensor.

### Arquitectura y Calibración de Telemetría 

Durante la integración, se identificó que el servidor TCP (la aplicación móvil) transmite la data cruda (*raw data*) del sensor con una orientación nativa invertida respecto al plano cartesiano estándar. Físicamente, Por ejemplo: al inclinar el dispositivo hacia la esquina superior derecha, el sistema registraba valores negativos en ambos ejes.

Para resolver esta discrepancia y alinear el modelo matemático con la inclinación física real del dispositivo, se implementó una **calibración global en el backend** (`app.py`). 

Se aplicó un factor de inversión matemática (`* -1`) directamente en la función de extracción de datos (`leer_sensor()`), actuando como una capa de abstracción de hardware. Esta decisión arquitectónica logra lo siguiente:
1. **Normalización centralizada:** Corrige la polaridad de los ejes de forma global antes del enrutamiento, enviando datos limpios a las plantillas de Flask.
2. **Coherencia HMI:** Garantiza que las tres interfaces (Matriz 4x4, Barras Dinámicas y Panel de Alertas) reaccionen en perfecta sincronía, asegurando que la respuesta visual en pantalla coincida intuitivamente con el movimiento de la mano del usuario.

### Restricciones Superadas:
* Todas las vistas incluyen el menú de navegación.
* **0% JavaScript:** La lógica dinámica, el cambio de colores y el dimensionamiento en las tres vistas se resolvió nativamente utilizando el motor de plantillas Jinja directamente sobre el código CSS.
---

## Vistas de la Aplicación Etapa 2


### Vista Principal (Etapa 2)
![Vista Matriz 4x4 Etapa 2](capturas/vista-final-etapa2.png)

### Vista 2: Barras Dinámicas
![Vista Barras](capturas/vista-2.png)

### Vista 3: Monitor de Cuadrantes
![Vista Cuadrantes](capturas/vista-3.png)
