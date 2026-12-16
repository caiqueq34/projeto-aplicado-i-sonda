"""Executa a extração opcional e a análise; erros interrompem o processo."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--planilha", type=Path, help="XLSX original, opcional")
    args = parser.parse_args()
    if args.planilha:
        subprocess.run([sys.executable, str(ROOT / "extrair_dados.py"),
                        str(args.planilha.resolve())], check=True)
    subprocess.run([sys.executable, str(ROOT / "analise_exploratoria.py")], check=True)
    print("Pipeline concluído. Consulte resultados/.")


if __name__ == "__main__":
    main()
