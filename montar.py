"""Monta o app de estudos num HTML só: shell.html + dados/*.js -> estudo.html

    python montar.py                    # usa a pasta dados/ (exemplo)
    python montar.py ../meus-dados      # usa os seus dados, guardados fora do repositório
"""
import io
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")

RAIZ = os.path.dirname(os.path.abspath(__file__))
DADOS = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(RAIZ, "dados")
DESTINO = os.path.join(RAIZ, "estudo.html")

# Ordem importa: config.js e prova.js primeiro (o resto usa CONFIG e DISC).
PARTES = ["config.js", "prova.js", "trilha.js", "resumos.js", "aulas.js",
          "videos.js", "provas.js", "questoes.js"]


def ler(p):
    with io.open(p, encoding="utf-8") as f:
        return f.read()


shell = ler(os.path.join(RAIZ, "shell.html"))
if "/*__DADOS__*/" not in shell:
    raise SystemExit("marcador /*__DADOS__*/ ausente no shell.html")

blocos = []
for nome in PARTES:
    caminho = os.path.join(DADOS, nome)
    if not os.path.exists(caminho):
        raise SystemExit(f"faltou {caminho}")
    txt = ler(caminho).strip()
    blocos.append(f"/* ===== {nome} ===== */\n{txt}")
    print(f"{nome:14s} {len(txt):8d} caracteres")

html = shell.replace("/*__DADOS__*/", "\n\n".join(blocos))
with io.open(DESTINO, "w", encoding="utf-8") as f:
    f.write(html)
print(f"\nGERADO: {DESTINO} ({len(html) / 1024:.1f} KB)")

# confere a sintaxe do JavaScript (precisa do Node.js)
ini = html.index("<script>") + len("<script>")
fim = html.rindex("</script>")
tmp = os.path.join(RAIZ, "_check.js")
io.open(tmp, "w", encoding="utf-8").write(html[ini:fim])
try:
    r = subprocess.run(["node", "--check", tmp], capture_output=True, text=True)
    print("node --check: OK" if r.returncode == 0 else "node --check FALHOU:\n" + r.stderr)
except FileNotFoundError:
    print("(Node.js não encontrado: pulei a checagem de sintaxe)")
finally:
    os.remove(tmp)
