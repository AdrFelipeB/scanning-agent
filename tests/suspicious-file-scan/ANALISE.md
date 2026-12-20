# Teste da skill: `suspicious-file-scan`

Arquivos de teste, criados só pra validar a lógica de detecção (nenhum é malware de verdade, nenhum foi executado).

## Caso 1: arquivo disfarçado

`Crack_Jogo_2024.jpg.exe`: nome de extensão dupla, conteúdo começando com os bytes de assinatura `MZ` (de um executável Windows real), sem nenhum payload funcional.

```
python3 scripts/analisar_arquivo.py tests/suspicious-file-scan/Crack_Jogo_2024.jpg.exe
```

**Saída real:**

```
=== Triagem estática do arquivo (nenhum código foi executado) ===
Nome do arquivo: Crack_Jogo_2024.jpg.exe
Extensão declarada: .exe
Tipo real (pela assinatura binária): Executável Windows (.exe, .dll)
Tamanho: 90 bytes
SHA-256: 65c6c780895692ce97de0c2902f9ac13c1419f61c51eef089dd8b31bef5b1cda
Entropia: 3.98 bits/byte (baixa (típica de texto simples ou dados repetitivos))

--- Informações de executável Windows (PE) ---
Assinatura digital (Authenticode): ausente
Observação: Começa com MZ, mas o cabeçalho PE não pôde ser lido (arquivo truncado ou corrompido).

Alertas encontrados:
 - ALERTA: nome de arquivo com extensão dupla suspeita ('.jpg' seguido de '.exe'). Isso é uma técnica clássica para disfarçar um executável de arquivo inofensivo.
 - ALERTA: executável Windows sem nenhuma assinatura digital. Não é prova de malware (muito software legítimo não é assinado), mas é um fator a mais de risco quando combinado com outros sinais.
```

A triagem identificou a extensão dupla e a ausência de assinatura. Como o arquivo de teste é só os bytes `MZ` seguidos de texto (não é um PE de verdade), o script também relata corretamente que o cabeçalho PE está truncado, sem quebrar.

## Caso 2: arquivo normal

`leia-me.txt`: arquivo de texto comum, extensão batendo com o conteúdo.

```
python3 scripts/analisar_arquivo.py tests/suspicious-file-scan/leia-me.txt
```

**Saída real:**

```
=== Triagem estática do arquivo (nenhum código foi executado) ===
Nome do arquivo: leia-me.txt
Extensão declarada: .txt
Tipo real (pela assinatura binária): Tipo não identificado pela assinatura (pode ser texto puro, formato não catalogado, ou arquivo corrompido)
Tamanho: 48 bytes
SHA-256: 3dcd6cca21bd0b9544cdba55d54be0e83c6c7854254d936dde9feb76f1729513
Entropia: 3.81 bits/byte (baixa (típica de texto simples ou dados repetitivos))

Nenhum alerta de extensão/tipo/assinatura encontrado nesta triagem estática.
```

Nenhum alerta, como esperado para um arquivo de texto comum sem nenhuma inconsistência.

## Caso 3: executável Windows real, sem assinatura

Para validar o parser do cabeçalho PE contra um executável de verdade (estruturalmente válido, não fabricado byte a byte), testei contra um `.exe` legítimo presente no próprio ambiente:

**Saída real:**

```
=== Triagem estática do arquivo (nenhum código foi executado) ===
Nome do arquivo: w64.exe
Extensão declarada: .exe
Tipo real (pela assinatura binária): Executável Windows (.exe, .dll)
Tamanho: 101888 bytes
SHA-256: 7a319ffaba23a017d7b1e18ba726ba6c54c53d6446db55f92af53c279894f8ad
Entropia: 6.07 bits/byte (média (comum em executáveis e documentos normais))

--- Informações de executável Windows (PE) ---
Data de compilação declarada: 2022-08-06 06:41:13 UTC
Assinatura digital (Authenticode): ausente

Alertas encontrados:
 - ALERTA: executável Windows sem nenhuma assinatura digital. Não é prova de malware (muito software legítimo não é assinado), mas é um fator a mais de risco quando combinado com outros sinais.
```

O script extraiu corretamente a data de compilação real embutida no cabeçalho e identificou a ausência de assinatura, sem nenhum falso alarme de extensão (a extensão `.exe` bate com o conteúdo).

## O que esse teste confirma

A triagem estática consegue, sem executar nada: identificar extensão dupla, calcular entropia, extrair data de compilação e detectar presença (ou ausência) de assinatura digital em executáveis Windows reais. Mais casos de teste do parser de assinatura (incluindo um bloco de certificado simulado) estão em [`../varredura-lote/VARREDURA.md`](../varredura-lote/VARREDURA.md), junto com o teste da varredura em lote de pasta.
