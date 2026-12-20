#!/usr/bin/env python3
"""
Varredura em lote: percorre uma pasta (ou um disco inteiro) procurando
arquivos com sinais de disfarce, SEM executar nada e sem calcular hash
de cada arquivo (isso ficaria lento demais em uma pasta grande).

Para cada arquivo, lê só os primeiros bytes (magic bytes) e o nome, o
suficiente para comparar o tipo real com a extensão declarada. Isso é
rápido mesmo em pastas com milhares de arquivos ou em um disco inteiro.

Só os arquivos sinalizados têm o SHA-256 calculado automaticamente, pra
já sair com o hash pronto pra checar a reputação (passo seguinte do
processo descrito em skills/suspicious-file-scan/SKILL.md).

Uso:
    python3 varrer_pasta.py <pasta_ou_disco> [--incluir-sistema]

Exemplos:
    python3 varrer_pasta.py ~/Downloads
    python3 varrer_pasta.py "C:\\" --incluir-sistema
"""

import hashlib
import os
import sys
import time

ASSINATURAS = {
    b"\x4d\x5a": "Executável Windows (.exe, .dll)",
    b"\x7fELF": "Executável Linux (ELF)",
    b"\xca\xfe\xba\xbe": "Executável macOS (Mach-O / universal binary)",
    b"\xff\xd8\xff": "Imagem JPEG",
    b"\x89PNG": "Imagem PNG",
    b"GIF8": "Imagem GIF",
    b"%PDF": "Documento PDF",
    b"PK\x03\x04": "Arquivo ZIP (ou formato baseado em ZIP: .docx, .apk, .jar)",
    b"Rar!": "Arquivo RAR",
    b"\x37\x7a\xbc\xaf\x27\x1c": "Arquivo 7-Zip",
}

EXTENSOES_EXECUTAVEIS = {
    ".exe", ".dll", ".bat", ".cmd", ".com", ".scr", ".msi", ".ps1", ".vbs", ".js",
}

EXTENSOES_NAO_EXECUTAVEIS_COMUNS = {
    ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".txt", ".pdf", ".doc", ".docx",
    ".mp3", ".mp4", ".avi", ".mkv",
}

# Pastas de sistema ignoradas por padrão: concentram milhares de binários
# assinados legítimos, e variam pouco pessoa a pessoa. Varredura completa
# de verdade (--incluir-sistema) ainda é possível, só não é o padrão porque
# fica muito mais lenta sem agregar sinal relevante na maioria dos casos.
PASTAS_SISTEMA_IGNORADAS = {
    "windows", "program files", "program files (x86)", "programdata",
    "$recycle.bin", "system volume information", "windowsapps",
    "node_modules", ".git",
}


def identificar_tipo_real(primeiros_bytes: bytes) -> str:
    for assinatura, descricao in ASSINATURAS.items():
        if primeiros_bytes.startswith(assinatura):
            return descricao
    return None


def checar_extensao_dupla(nome_arquivo: str) -> str:
    partes = nome_arquivo.lower().split(".")
    if len(partes) >= 3:
        extensao_final = "." + partes[-1]
        extensao_penultima = "." + partes[-2]
        if (
            extensao_final in EXTENSOES_EXECUTAVEIS
            and extensao_penultima in EXTENSOES_NAO_EXECUTAVEIS_COMUNS
        ):
            return f"extensão dupla suspeita ('{extensao_penultima}' + '{extensao_final}')"
    return None


def calcular_sha256(caminho: str) -> str:
    sha256 = hashlib.sha256()
    try:
        with open(caminho, "rb") as f:
            for bloco in iter(lambda: f.read(1024 * 1024), b""):
                sha256.update(bloco)
        return sha256.hexdigest()
    except OSError:
        return "(não foi possível ler o arquivo para calcular o hash)"


def varrer(raiz: str, incluir_sistema: bool) -> None:
    if not os.path.isdir(raiz):
        print(f"Pasta não encontrada: {raiz}")
        sys.exit(1)

    inicio = time.time()
    total_arquivos = 0
    total_pastas_puladas = 0
    total_erros_leitura = 0
    flagados = []

    for pasta_atual, subpastas, arquivos in os.walk(raiz, topdown=True, onerror=lambda e: None):
        if not incluir_sistema:
            nome_pasta = os.path.basename(pasta_atual).lower()
            if nome_pasta in PASTAS_SISTEMA_IGNORADAS:
                subpastas[:] = []
                total_pastas_puladas += 1
                continue

        for nome_arquivo in arquivos:
            caminho_completo = os.path.join(pasta_atual, nome_arquivo)
            total_arquivos += 1

            try:
                with open(caminho_completo, "rb") as f:
                    primeiros_bytes = f.read(16)
            except (OSError, PermissionError):
                total_erros_leitura += 1
                continue

            motivos = []

            motivo_extensao = checar_extensao_dupla(nome_arquivo)
            if motivo_extensao:
                motivos.append(motivo_extensao)

            extensao_declarada = os.path.splitext(nome_arquivo)[1].lower()
            tipo_real = identificar_tipo_real(primeiros_bytes)
            e_executavel_declarado = extensao_declarada in EXTENSOES_EXECUTAVEIS
            e_executavel_real = tipo_real is not None and tipo_real.startswith("Executável")
            if e_executavel_real and not e_executavel_declarado:
                motivos.append(
                    f"conteúdo é {tipo_real}, mas a extensão ({extensao_declarada or 'nenhuma'}) não indica isso"
                )

            if motivos:
                flagados.append({
                    "caminho": caminho_completo,
                    "motivos": motivos,
                    "hash": calcular_sha256(caminho_completo),
                })

    duracao = time.time() - inicio

    print("=== Varredura concluída (nenhum arquivo foi executado) ===")
    print(f"Pasta raiz: {raiz}")
    print(f"Arquivos verificados: {total_arquivos}")
    print(f"Pastas de sistema puladas: {total_pastas_puladas}" + ("" if not incluir_sistema else " (nenhuma, --incluir-sistema ativo)"))
    if total_erros_leitura:
        print(f"Arquivos que não puderam ser lidos (sem permissão, etc.): {total_erros_leitura}")
    print(f"Tempo total: {duracao:.1f} segundos")
    print()

    if not flagados:
        print("Nenhum arquivo com sinal de disfarce encontrado nesta varredura.")
        print("Isso não é garantia de que não há risco algum, só que não há esse tipo de sinal.")
        return

    print(f"{len(flagados)} arquivo(s) sinalizado(s) para análise mais profunda:\n")
    for item in flagados:
        print(f"- {item['caminho']}")
        for motivo in item["motivos"]:
            print(f"    motivo: {motivo}")
        print(f"    SHA-256: {item['hash']}")

    print(
        "\nPróximo passo para cada um dos arquivos acima: rode "
        "'python3 scripts/analisar_arquivo.py <caminho>' para a análise completa "
        "(entropia, assinatura digital) e siga o processo de "
        "skills/suspicious-file-scan/SKILL.md a partir do passo 3 (reputação do hash)."
    )


if __name__ == "__main__":
    args = sys.argv[1:]
    incluir_sistema = "--incluir-sistema" in args
    args = [a for a in args if a != "--incluir-sistema"]

    if len(args) != 1:
        print("Uso: python3 varrer_pasta.py <pasta_ou_disco> [--incluir-sistema]")
        sys.exit(1)

    varrer(args[0], incluir_sistema)
