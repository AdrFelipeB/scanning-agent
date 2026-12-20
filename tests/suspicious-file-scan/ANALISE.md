# Teste da skill: `suspicious-file-scan`

Dois arquivos de teste, criados só pra validar a triagem (nenhum é malware de verdade, nenhum foi executado).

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

Alertas encontrados:
 - ALERTA: nome de arquivo com extensão dupla suspeita ('.jpg' seguido de '.exe'). Isso é uma técnica clássica para disfarçar um executável de arquivo inofensivo.
```

A triagem identificou corretamente a extensão dupla, sinal clássico de disfarce. O próximo passo real (que a skill orienta) seria buscar esse hash numa fonte pública de reputação antes de qualquer decisão.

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

Nenhum alerta de extensão/tipo encontrado nesta triagem estática.
```

Nenhum alerta, como esperado para um arquivo de texto comum sem nenhuma inconsistência.

## O que esse teste confirma

A triagem estática consegue, sem executar nada, separar um sinal real de disfarce (extensão dupla + tipo real incompatível) de um arquivo comum. Isso é só a primeira camada do processo da skill: na conversa real, o agente ainda cruzaria o hash com uma fonte de reputação pública antes de dar o veredito final, e nunca concluiria "seguro" ou "malicioso" só com esses dados locais.
