#!/usr/bin/env python3
"""
Triagem estática de um arquivo suspeito: NUNCA executa o arquivo analisado.
Usado pela skill suspicious-file-scan.

Extrai: nome, extensão declarada, tipo real pela assinatura binária
(magic bytes), tamanho, hash SHA-256, entropia (indício de empacotamento
ou criptografia), sinais de extensão enganosa e, para executáveis Windows
(PE), presença de assinatura digital (Authenticode) e data de compilação.

A checagem de reputação do hash (ex: VirusTotal) NÃO é feita aqui:
isso é responsabilidade do agente, usando a ferramenta de busca do
harness, nunca um script (ver regra 6 do AGENTS.md).

Uso:
    python3 analisar_arquivo.py <caminho_do_arquivo>
"""

import hashlib
import math
import os
import struct
import sys
from datetime import datetime, timezone

try:
    from cryptography.hazmat.primitives.serialization import pkcs7
    TEM_CRYPTOGRAPHY = True
except ImportError:
    TEM_CRYPTOGRAPHY = False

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

TAMANHO_BLOCO = 1024 * 1024  # 1 MiB por leitura


def identificar_tipo_real(primeiros_bytes: bytes) -> str:
    for assinatura, descricao in ASSINATURAS.items():
        if primeiros_bytes.startswith(assinatura):
            return descricao
    return "Tipo não identificado pela assinatura (pode ser texto puro, formato não catalogado, ou arquivo corrompido)"


def calcular_hash_e_entropia(caminho: str) -> tuple:
    """Uma única leitura do arquivo calcula o hash SHA-256 e a entropia de
    Shannon (0 a 8 bits por byte). Entropia alta (perto de 8) é típica de
    arquivos comprimidos, criptografados ou empacotados: isso não prova
    nada sozinho, mas é mais um sinal a cruzar com o resto da análise."""
    sha256 = hashlib.sha256()
    contagem = [0] * 256
    total_bytes = 0

    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(TAMANHO_BLOCO), b""):
            sha256.update(bloco)
            total_bytes += len(bloco)
            for byte in bloco:
                contagem[byte] += 1

    entropia = 0.0
    if total_bytes > 0:
        for c in contagem:
            if c:
                p = c / total_bytes
                entropia -= p * math.log2(p)

    return sha256.hexdigest(), entropia


def classificar_entropia(entropia: float) -> str:
    if entropia >= 7.2:
        return "alta (típica de arquivo comprimido, criptografado ou empacotado)"
    if entropia >= 5.0:
        return "média (comum em executáveis e documentos normais)"
    return "baixa (típica de texto simples ou dados repetitivos)"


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


def analisar_assinatura_pe(caminho: str) -> dict:
    """Lê o cabeçalho de um executável Windows (PE) para checar se existe
    uma assinatura digital (Authenticode) embutida, e tenta identificar
    quem assinou. Não executa nada, só interpreta a estrutura do arquivo."""
    resultado = {
        "e_pe": False,
        "timestamp_compilacao": None,
        "tem_assinatura": False,
        "tamanho_assinatura": 0,
        "assinante": None,
        "observacao": None,
    }

    try:
        with open(caminho, "rb") as f:
            dados = f.read()

        if len(dados) < 0x40 or dados[0:2] != b"MZ":
            return resultado

        e_lfanew = struct.unpack_from("<I", dados, 0x3C)[0]
        if e_lfanew + 24 > len(dados) or dados[e_lfanew:e_lfanew + 4] != b"PE\x00\x00":
            resultado["observacao"] = "Começa com MZ, mas o cabeçalho PE não pôde ser lido (arquivo truncado ou corrompido)."
            return resultado

        resultado["e_pe"] = True

        file_header_offset = e_lfanew + 4
        timestamp = struct.unpack_from("<I", dados, file_header_offset + 4)[0]
        if timestamp:
            try:
                resultado["timestamp_compilacao"] = datetime.fromtimestamp(
                    timestamp, tz=timezone.utc
                ).strftime("%Y-%m-%d %H:%M:%S UTC")
            except (OverflowError, OSError, ValueError):
                resultado["timestamp_compilacao"] = None

        size_of_optional_header = struct.unpack_from("<H", dados, file_header_offset + 16)[0]
        optional_header_offset = file_header_offset + 20
        if size_of_optional_header < 2 or optional_header_offset + 2 > len(dados):
            resultado["observacao"] = "Cabeçalho opcional do PE ausente ou incompleto."
            return resultado

        magic = struct.unpack_from("<H", dados, optional_header_offset)[0]
        if magic == 0x10B:  # PE32
            offset_data_directories = optional_header_offset + 96
        elif magic == 0x20B:  # PE32+
            offset_data_directories = optional_header_offset + 112
        else:
            resultado["observacao"] = "Formato de cabeçalho opcional não reconhecido."
            return resultado

        # Entrada 4 (0-indexada) do array de Data Directories = Certificate Table
        offset_security_dir = offset_data_directories + (4 * 8)
        if offset_security_dir + 8 > len(dados):
            resultado["observacao"] = "Tabela de diretórios de dados incompleta."
            return resultado

        cert_offset, cert_size = struct.unpack_from("<II", dados, offset_security_dir)

        if cert_size == 0 or cert_offset == 0:
            return resultado  # sem assinatura, nada mais a fazer

        resultado["tem_assinatura"] = True
        resultado["tamanho_assinatura"] = cert_size

        if cert_offset + cert_size > len(dados):
            resultado["observacao"] = "Bloco de assinatura declarado, mas incompleto no arquivo."
            return resultado

        # WIN_CERTIFICATE: dwLength(4) wRevision(2) wCertificateType(2) bCertificate(...)
        certificado_bruto = dados[cert_offset + 8: cert_offset + cert_size]

        if not TEM_CRYPTOGRAPHY:
            resultado["observacao"] = (
                "Biblioteca 'cryptography' não disponível: assinatura detectada, "
                "mas não foi possível extrair o nome do assinante."
            )
            return resultado

        try:
            certs = pkcs7.load_der_pkcs7_certificates(certificado_bruto)
            if certs:
                assunto = certs[0].subject
                try:
                    cn = assunto.get_attributes_for_oid(
                        __import__("cryptography.x509.oid", fromlist=["NameOID"]).NameOID.COMMON_NAME
                    )
                    resultado["assinante"] = cn[0].value if cn else str(assunto)
                except Exception:
                    resultado["assinante"] = str(assunto)
        except Exception:
            resultado["observacao"] = (
                "Assinatura presente, mas não foi possível interpretar o certificado "
                "(formato incomum ou assinatura malformada)."
            )

    except (OSError, struct.error) as e:
        resultado["observacao"] = f"Não foi possível interpretar o cabeçalho PE ({e})."

    return resultado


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
    hash_sha256, entropia = calcular_hash_e_entropia(caminho)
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
    print(f"Entropia: {entropia:.2f} bits/byte ({classificar_entropia(entropia)})")

    if tipo_real.startswith("Executável Windows"):
        pe = analisar_assinatura_pe(caminho)
        print()
        print("--- Informações de executável Windows (PE) ---")
        if pe["timestamp_compilacao"]:
            print(f"Data de compilação declarada: {pe['timestamp_compilacao']}")
        if pe["tem_assinatura"]:
            print(f"Assinatura digital (Authenticode): presente ({pe['tamanho_assinatura']} bytes)")
            if pe["assinante"]:
                print(f"Assinante identificado: {pe['assinante']}")
        else:
            print("Assinatura digital (Authenticode): ausente")
            alertas.append(
                "ALERTA: executável Windows sem nenhuma assinatura digital. "
                "Não é prova de malware (muito software legítimo não é assinado), "
                "mas é um fator a mais de risco quando combinado com outros sinais."
            )
        if pe["observacao"]:
            print(f"Observação: {pe['observacao']}")

    if alertas:
        print("\nAlertas encontrados:")
        for alerta in alertas:
            print(f" - {alerta}")
    else:
        print("\nNenhum alerta de extensão/tipo/assinatura encontrado nesta triagem estática.")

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
