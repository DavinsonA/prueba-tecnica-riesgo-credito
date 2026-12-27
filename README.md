# Prueba técnica: Científico de Datos en Riesgo de Crédito

Solución de una prueba técnica de ciencia de datos en riesgo de crédito para una entidad financiera colombiana. La prueba tiene tres focos:

1. Modelo de calificación de clientes para un producto nuevo de consumo.
2. Comparación de dos puntajes propuestos para definir el nivel de provisión.
3. Variables macroeconómicas de interés para el monitoreo de un producto de consumo.


## Estructura del repositorio
```text
├── src/credit_risk/
├── .gitignore
├── .python-version
├── pyproject.toml
├── README.md
└── uv.lock
```
## Datos
Los datos no se incluyen en el repositorio. Se deben colocar en la carpeta `data/raw/` para que los scripts y notebooks funcionen correctamente.

## Cómo reproducir
Requiere [uv](https://docs.astral.sh/uv/)

```bash
uv sync --locked
```
