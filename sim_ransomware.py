from pathlib import Path
from cryptography.fernet import Fernet

BASE_DIR = Path("lab_teste")
KEY_FILE = BASE_DIR / "chave_teste.key"
NOTE_FILE = BASE_DIR / "LEIA_ME_RESGATE_SIMULADO.txt"


def preparar_ambiente() -> None:
    BASE_DIR.mkdir(exist_ok=True)
    amostras = {
        "nota1.txt": "Conteudo de teste 1 para simulacao de criptografia.",
        "relatorio.txt": "Dados ficticios de laboratorio.",
    }
    for nome, conteudo in amostras.items():
        caminho = BASE_DIR / nome
        if not caminho.exists():
            caminho.write_text(conteudo, encoding="utf-8")

    if not KEY_FILE.exists():
        KEY_FILE.write_bytes(Fernet.generate_key())


def listar_alvos() -> list[Path]:
    return [
        arq for arq in BASE_DIR.iterdir()
        if arq.is_file() and arq.name not in {KEY_FILE.name, NOTE_FILE.name}
    ]


def criptografar() -> None:
    fernet = Fernet(KEY_FILE.read_bytes())
    for arquivo in listar_alvos():
        dados = arquivo.read_bytes()
        arquivo.write_bytes(fernet.encrypt(dados))

    NOTE_FILE.write_text(
        "SIMULACAO EDUCACIONAL: Os arquivos da pasta lab_teste foram criptografados.\n"
        "Use a opcao 'descriptografar' deste script com a chave de teste para restaurar.\n",
        encoding="utf-8",
    )
    print("Arquivos de teste criptografados com sucesso.")


def descriptografar() -> None:
    fernet = Fernet(KEY_FILE.read_bytes())
    for arquivo in listar_alvos():
        dados = arquivo.read_bytes()
        arquivo.write_bytes(fernet.decrypt(dados))
    print("Arquivos de teste restaurados com sucesso.")


if __name__ == "__main__":
    preparar_ambiente()
    acao = input("Digite 'c' para criptografar ou 'd' para descriptografar: ").strip().lower()
    if acao == "c":
        criptografar()
    elif acao == "d":
        descriptografar()
    else:
        print("Opcao invalida.")