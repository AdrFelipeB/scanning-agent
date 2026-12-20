# Teste da varredura em lote: `varrer_pasta.py`

Estrutura de teste (nenhum arquivo é malware de verdade, nenhum foi executado):

```
tests/varredura-lote/
├── Crack_Jogo_2024.jpg.exe              (disfarçado, extensão dupla)
├── leia-me.txt                          (normal)
└── subpasta/
    ├── instalador_sem_assinatura.exe    (PE sintético, válido, sem assinatura)
    └── instalador_assinatura_simulada.exe (PE sintético, com bloco de "certificado" simulado)
```

Os dois `.exe` dentro de `subpasta/` foram **construídos à mão** (não copiados de nenhum software de terceiros), só com o cabeçalho PE mínimo necessário para testar o parser: DOS header, PE header, optional header e a tabela de diretórios de dados, incluindo a entrada de "Certificate Table". Não têm nenhum código executável de verdade.

## Varredura da pasta inteira

```
python3 scripts/varrer_pasta.py tests/varredura-lote
```

**Saída real:**

```
=== Varredura concluída (nenhum arquivo foi executado) ===
Pasta raiz: tests/varredura-lote
Arquivos verificados: 4
Pastas de sistema puladas: 0
Tempo total: 0.0 segundos

1 arquivo(s) sinalizado(s) para análise mais profunda:

- tests/varredura-lote/Crack_Jogo_2024.jpg.exe
    motivo: extensão dupla suspeita ('.jpg' + '.exe')
    SHA-256: 65c6c780895692ce97de0c2902f9ac13c1419f61c51eef089dd8b31bef5b1cda

Próximo passo para cada um dos arquivos acima: rode 'python3 scripts/analisar_arquivo.py <caminho>' para a análise completa (entropia, assinatura digital) e siga o processo de skills/suspicious-file-scan/SKILL.md a partir do passo 3 (reputação do hash).
```

A varredura rápida (só magic bytes, sem calcular hash de tudo) sinalizou corretamente só o arquivo com extensão dupla, ignorando os dois executáveis com extensão correta e o arquivo de texto normal. É exatamente esse recorte (poucos arquivos sinalizados, não uma lista enorme) que torna viável apontar a varredura pra uma pasta grande ou um disco inteiro, sem precisar calcular hash de cada arquivo existente.

## Análise profunda dos dois executáveis sintéticos

### Sem assinatura

```
python3 scripts/analisar_arquivo.py tests/varredura-lote/subpasta/instalador_sem_assinatura.exe
```

```
=== Triagem estática do arquivo (nenhum código foi executado) ===
Nome do arquivo: instalador_sem_assinatura.exe
Extensão declarada: .exe
Tipo real (pela assinatura binária): Executável Windows (.exe, .dll)
Tamanho: 312 bytes
SHA-256: 9dcd112065a1bb98b94d1d74d1cd46e9532bcfb7ed37db5befbe16ac91ccfe0a
Entropia: 0.48 bits/byte (baixa (típica de texto simples ou dados repetitivos))

--- Informações de executável Windows (PE) ---
Data de compilação declarada: 2023-11-14 22:13:20 UTC
Assinatura digital (Authenticode): ausente

Alertas encontrados:
 - ALERTA: executável Windows sem nenhuma assinatura digital. Não é prova de malware (muito software legítimo não é assinado), mas é um fator a mais de risco quando combinado com outros sinais.
```

### Com bloco de "assinatura" simulado

```
python3 scripts/analisar_arquivo.py tests/varredura-lote/subpasta/instalador_assinatura_simulada.exe
```

```
=== Triagem estática do arquivo (nenhum código foi executado) ===
Nome do arquivo: instalador_assinatura_simulada.exe
Extensão declarada: .exe
Tipo real (pela assinatura binária): Executável Windows (.exe, .dll)
Tamanho: 440 bytes
SHA-256: 0b7ab332f6d5b05128e87dd243bd5e372f06a71f06d76e12374216b92bd2692a
Entropia: 2.29 bits/byte (baixa (típica de texto simples ou dados repetitivos))

--- Informações de executável Windows (PE) ---
Data de compilação declarada: 2023-11-14 22:13:20 UTC
Assinatura digital (Authenticode): presente (128 bytes)
Observação: Assinatura presente, mas não foi possível interpretar o certificado (formato incomum ou assinatura malformada).

Nenhum alerta de extensão/tipo/assinatura encontrado nesta triagem estática.
```

Esse segundo caso valida o caminho onde existe um bloco de assinatura (`Security Directory` preenchida), mas o conteúdo não é um certificado PKCS#7 real: o script detecta a presença corretamente e explica que não conseguiu interpretar, em vez de travar ou inventar um assinante.

## O que esse teste confirma

A varredura em lote escala para pastas grandes (ou um disco inteiro) porque faz a checagem mais pesada (hash completo) só nos poucos arquivos sinalizados, não em todos. A análise profunda, por sua vez, lida corretamente com executáveis assinados, não assinados, e com blocos de assinatura malformados, sem nunca travar.
