"""Junta as telas (PNG) e o texto do post num arquivo .zip pronto para baixar.

Uso: python3 empacotar.py <pasta-das-telas> <legenda.txt> <saida.zip>

O zip fica com:
  tela-01.png, tela-02.png, ...   (na ordem do carrossel)
  legenda.txt                     (legenda, hashtags e horário, para copiar e colar)
"""
import sys
import zipfile
from pathlib import Path


def main() -> None:
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    telas_dir, legenda, saida = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])

    telas = sorted(telas_dir.glob("tela-*.png"))
    if not telas:
        sys.exit(f"Nenhuma tela-*.png encontrada em {telas_dir}")
    if not legenda.is_file():
        sys.exit(f"Arquivo de legenda não encontrado: {legenda}")

    saida.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(saida, "w", zipfile.ZIP_DEFLATED) as z:
        for t in telas:
            z.write(t, t.name)
        z.write(legenda, "legenda.txt")

    print(f"{saida} ({len(telas)} telas + legenda.txt)")


if __name__ == "__main__":
    main()
