# BlogListo

**ES** — Borrador de blog con fuentes verificadas: estructura de 600-900 palabras, citas de tus fuentes y compuerta anti-invento. Si no hay fuentes, marca sin_fuentes y no inventa datos.
Sin nube, sin claves, sin dependencias: Python 3 stdlib, todo local.

**EN** — Blog draft with verified sources: 600-900 word structure, quotes from your sources and an anti-invention gate. No sources means a sin_fuentes draft, never invented data.
No cloud, no API keys, no dependencies: Python 3 stdlib, fully local.

**IT** — Bozza di blog con fonti verificate: struttura 600-900 parole, citazioni dalle tue fonti e barriera anti-invenzione. Senza fonti marca sin_fuentes, mai dati inventati.
Nessun cloud, nessuna chiave, nessuna dipendenza: Python 3 stdlib, tutto in locale.

## Uso / Usage / Uso

```bash
pip install .
blog-listo "IA en el taller" examples/fuentes.txt
# sin instalar:
PYTHONPATH=src python3 -m bloglisto "IA en el taller" examples/fuentes.txt
```

## Ejemplo / Example / Esempio

Con fuentes reales sale la estructura completa con las citas; con fuentes cortas o vacías sale un borrador `sin_fuentes` que no se publica. Código de salida 1 en ese caso.

Tests: `python3 -m unittest discover -s tests`.

## Límites honestos / Honest limits / Limiti onesti

No escribe el artículo por vos ni verifica que tus fuentes sean verdaderas: ordena, cita y frena el invento. La voz y la experiencia las ponés vos.

Creado con ARTGA, el sistema multiagente de Gaston, dirigido por Muse.
Licencia MIT.
