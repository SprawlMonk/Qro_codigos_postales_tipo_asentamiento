# Códigos postales e inmuebles de Querétaro

Análisis con pandas de los asentamientos del municipio de Querétaro por código postal, y de anuncios de inmuebles en venta y renta recopilados el 3 de abril de 2026.

## Datos

- `data/codigos_postales.csv`: 949 asentamientos de Correos de México, con código postal, tipo y nombre.
- `data/queretaro_inmuebles_combined_2026-04-03.csv`: 9,499 anuncios con título, precio, ubicación, características, tipo de operación y tipo de inmueble. Hay filas repetidas y algunas mal capturadas.

## Cómo correrlo

```bash
pip install -r requirements.txt jupyterlab
jupyter lab qro.ipynb
```

## Pendiente

Los rangos de códigos postales por delegación en `get_delegacion` son provisionales: algunos se traslapan, y los de `test_delegacion.py` son distintos a los del notebook.
