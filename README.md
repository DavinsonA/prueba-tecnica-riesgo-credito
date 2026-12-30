# Prueba técnica: Científico de Datos en Riesgo de Crédito

Solución de una prueba técnica de ciencia de datos en riesgo de crédito para una entidad financiera colombiana. La prueba tiene tres focos:

1. Modelo de calificación de clientes para un producto nuevo de consumo.
2. Comparación de dos puntajes propuestos para definir el nivel de provisión.
3. Variables macroeconómicas de interés para el monitoreo de un producto de consumo.

## Resultados de interés

| Parte | Resultado | Cifra | Cuaderno |
|---|---|---|---|
| 1 | Incumplimiento definido con `Mora60` | 504 malos de 4.315 (11,7 %) | `parte_1/02` |
| 1 | Modelo de cuatro variables, medido en clientes posteriores | AUC 0,621 (0,578 a 0,661), con 203 malos | `parte_1/05` |
| 1 | Dos niveles de riesgo | 8,7 % y 17,8 % de malos en la prueba | `parte_1/06` |
| 1 | Política recomendada: ofrecer el producto solo al nivel bajo | Reduce la pérdida 55 % frente a aprobar a todos con el mismo cupo, dejando de atender al 40 % | `parte_1/06` |
| 2 | Ningún puntaje separa buenos de malos | AUC 0,499 (0,496 a 0,503) y 0,502 (0,498 a 0,505) | `parte_2/02` |
| 2 | Si hay que elegir, `PuntajeAB`, por cobertura | 100 % frente a 93,4 %, 85,5 % y 86,9 % | `parte_2/04` |

## Estructura del repositorio
```text
├── notebooks/
│   ├── parte_1/
│   │   ├── 01_entendimiento_datos.ipynb
│   │   ├── 02_target_incumplimiento.ipynb
│   │   ├── 03_particion_datos.ipynb
│   │   ├── 04_limpieza_cortes_eda.ipynb
│   │   ├── 05_modelado.ipynb
│   │   └── 06_probabilidades_decision.ipynb
│   └── parte_2/
│       ├── 01_entendimiento_datos.ipynb
│       ├── 02_capacidad_discriminante.ipynb
│       ├── 03_estabilidad.ipynb
│       └── 04_distribucion_recomendacion.ipynb
├── src/credit_risk/
│   ├── binning.py      # cortes, grupos y peso de evidencia
│   ├── split.py        # partición por fecha
│   └── model.py        # modelo final
├── pyproject.toml
├── uv.lock
└── README.md
```
## Datos
Los datos no se incluyen en el repositorio. Los cuadernos esperan estos dos archivos en la carpeta `data/raw/`:

- `ProductoNuevo.xlsx`
- `ModelosCompetencia.xlsx`

## Cómo reproducir
Requiere [uv](https://docs.astral.sh/uv/).

```bash
uv sync --locked
```
