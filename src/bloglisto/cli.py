import argparse, json, sys
from pathlib import Path
from .core import draft

def main(argv=None):
    p = argparse.ArgumentParser(prog="blog-listo",
        description="Borrador de blog con fuentes verificadas; sin fuentes marca sin_fuentes y no inventa.")
    p.add_argument("tema", help="tema del artículo")
    p.add_argument("fuentes", help="archivo TXT/MD con las fuentes")
    p.add_argument("--json", action="store_true", help="salida JSON (sin el borrador completo)")
    a = p.parse_args(argv)
    r = draft(a.tema, Path(a.fuentes).read_text(encoding="utf-8"))
    if a.json:
        print(json.dumps({k: v for k, v in r.items() if k != "borrador"}, ensure_ascii=False, indent=2))
    else:
        print(r["borrador"])
    return 1 if r["estado"] == "sin_fuentes" else 0

if __name__ == "__main__":
    sys.exit(main())
