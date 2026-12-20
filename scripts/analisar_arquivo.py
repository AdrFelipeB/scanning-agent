#!/usr/bin/env python3
"""
Triagem estática de um arquivo suspeito: NUNCA executa o arquivo analisado.
Usado pela skill suspicious-file-scan.

Extrai: nome, extensão declarada, tipo real pela assinatura binária
(magic bytes), tamanho, hash SHA-256 e sinais de extensão enganosa.

A checagem de reputação do hash (ex: VirusTotal) NÃO é feita aqui:
isso é responsabilidade do agente, usando a ferramenta de busca do
harness, nunca um script (ver regra 8 do AGENTS.md).

Uso:
    python3 analisar_arquivo.py <caminho_do_arquivo>
"""

import hashlib
import os
import sys

# Assinaturas binárias (magic bytes) mais comuns. Lista não exaustiva,
# cobre os formatos mais relevantes para este tipo de triagem.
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


def identificar_tipo_real(primeiros_bytes: bytes) -> str:
    for assinatura, descricao in ASSINATURAS.items():
        if primeiros_bytes.startswith(assinatura):
            return descricao
    return "Tipo não identificado pela assinatura (pode ser texto puro, formato não catalogado, ou arquivo corrompido)"


def calcular_sha256(caminho: str) -> str:
    sha256 = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(65536), b""):
            sha256.update(bloco)
    return sha256.hexdigest()


def checar_extensao_dupla(nome_arquivo: str) -> list:
    alertas = []
    partes = nome_arquivo.lower().split(".")
    if len(partes) >= 3:
        extensao_final = "." + partes[-1]
        extensao_penultima = "." + partes[-2]
        if (
            extensao_final in EXTENSOES_EXECUTAVEIS
            and extensao_penultima in EXTENSOES_NAO_EXECUTAVEIS_COMUNS
        ):
            alertas.append(
                f"ALERTA: nome de arquivo com extensão dupla suspeita "
                f"('{extensao_penultima}' seguido de '{extensao_final}'). "
                f"Isso é uma técnica clássica para disfarçar um executável de arquivo inofensivo."
            )
    return alertas


def analisar(caminho: str) -> None:
    if not os.path.isfile(caminho):
        print(f"Arquivo não encontrado: {caminho}")
        sys.exit(1)

    nome_arquivo = os.path.basename(caminho)
    extensao_declarada = os.path.splitext(nome_arquivo)[1].lower() or "(sem extensão)"
    tamanho_bytes = os.path.getsize(caminho)

    with open(caminho, "rb") as f:
        primeiros_bytes = f.read(16)

    tipo_real = identificar_tipo_real(primeiros_bytes)
    hash_sha256 = calcular_sha256(caminho)
    alertas = checar_extensao_dupla(nome_arquivo)

    e_executavel_declarado = extensao_declarada in EXTENSOES_EXECUTAVEIS
    e_executavel_real = any(
        tipo_real.startswith(prefixo)
        for prefixo in ("Executável Windows", "Executável Linux", "Executável macOS")
    )
    if e_executavel_real and not e_executavel_declarado:
        alertas.append(
            "ALERTA: o conteúdo do arquivo é um executável de verdade, "
            "mas a extensão declarada não indica isso. Tipo real disfarçado."
        )

    print("=== Triagem estática do arquivo (nenhum código foi executado) ===")
    print(f"Nome do arquivo: {nome_arquivo}")
    print(f"Extensão declarada: {extensao_declarada}")
    print(f"Tipo real (pela assinatura binária): {tipo_real}")
    print(f"Tamanho: {tamanho_bytes} bytes")
    print(f"SHA-256: {hash_sha256}")

    if alertas:
        print("\nAlertas encontrados:")
        for alerta in alertas:
            print(f" - {alerta}")
    else:
        print("\nNenhum alerta de extensão/tipo encontrado nesta triagem estática.")

    print(
        "\nPróximo passo: busque o hash SHA-256 acima em uma fonte pública de "
        "reputação (ex: virustotal.com/gui/file/<hash>) antes de decidir se o "
        "arquivo é seguro. Esta triagem local não substitui essa checagem."
    )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python3 analisar_arquivo.py <caminho_do_arquivo>")
        sys.exit(1)
    analisar(sys.argv[1])
