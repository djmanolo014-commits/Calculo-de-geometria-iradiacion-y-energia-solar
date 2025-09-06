# Cálculo de Irradiancia Solar y Energía Generada por Panel Solar

Este proyecto calcula la irradiancia solar global y la energía generada por un panel solar inclinado en una ubicación específica y un día determinado. Además, genera gráficos y una tabla con los resultados.

## Descripción

El código estima la irradiancia solar directa y difusa sobre un panel solar con una inclinación y orientación dadas, para un día del año y una ubicación geográfica específica (latitud y longitud). Calcula la energía generada por el panel en intervalos horarios y genera gráficos de irradiancia, energía y ángulo solar, así como una tabla resumen.

## Tecnologías y librerías usadas

- Python 3
- [Matplotlib](https://matplotlib.org/) para gráficos
- [NumPy](https://numpy.org/) para manejo de arreglos y cálculos numéricos
- [Pandas](https://pandas.pydata.org/) para manejo de datos en tablas
- [math](https://math.org/) para calculos matematicos

## Parámetros configurables

- Latitud y longitud de la ubicación (en grados decimales)
- Día del año (número entero)
- Área del panel solar (m²)
- Eficiencia del panel solar (decimal)
- Inclinación y azimuth del panel (en radianes)
- Constante solar (W/m²)

## Cómo usar

1. Instala las dependencias necesarias:

```bash
pip install matplotlib numpy pandas