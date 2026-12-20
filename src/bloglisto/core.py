"""BlogListo: borrador con compuerta anti-invento. Sin fuentes, no inventa."""
import re

MIN_FUENTE = 300

def _parrafos(texto):
    return [p.strip() for p in re.split(r"\n\s*\n", texto) if len(p.strip()) >= 40]

def draft(tema, fuentes_texto):
    fuentes = _parrafos(fuentes_texto or "")
    util = sum(len(f) for f in fuentes)
    if util < MIN_FUENTE:
        cuerpo = (f"# {tema}\n\n⚠️ **sin_fuentes**: no hay fuentes suficientes "
                  f"({util} caracteres útiles, mínimo {MIN_FUENTE}). "
                  "Este borrador NO se publica: conseguí fuentes reales y volvé a correrlo.\n\n"
                  "## Qué falta\n- Fuentes verificables sobre el tema (notas, datos, documentos).\n"
                  "- Tu experiencia propia para el ejemplo concreto.\n")
        return {"estado": "sin_fuentes", "tema": tema, "palabras": len(cuerpo.split()),
                "fuentes": len(fuentes), "borrador": cuerpo}
    citas = "\n\n".join(f"> {f}" for f in fuentes[:4])
    cuerpo = f"""# {tema}

## El problema, en criollo
[Completar con tu experiencia: qué te pasó, dónde, cuándo. Sin inventar cifras.]

## Lo que dicen las fuentes
{citas}

## Qué significa para vos
[Tu opinión, separada de los datos: qué harías distinto después de leer esto.]

## Ejemplo concreto
[Un caso real tuyo o de tu trabajo. Si no hay caso, decirlo: no inventar uno.]

## Cierre
[Una idea para llevarse y una pregunta para el lector.]

---
Meta: objetivo 600-900 palabras · fuentes citadas: {len(fuentes[:4])} · revisar que cada cifra del texto final salga de las fuentes de arriba.
"""
    return {"estado": "borrador", "tema": tema, "palabras": len(cuerpo.split()),
            "fuentes": len(fuentes), "borrador": cuerpo}

def render_markdown(r):
    return r["borrador"]
