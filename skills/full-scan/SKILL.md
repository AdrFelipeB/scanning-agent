---
name: full-scan
description: Use quando a pessoa pedir uma varredura completa, em uma pasta inteira ou no computador todo, não em um arquivo só. Diferente da triagem de um único arquivo, ela primeiro faz uma passada rápida pra encontrar poucos candidatos suspeitos, e só então aprofunda a análise neles.
---

# Skill: Varredura completa (pasta ou computador inteiro)

Faz uma varredura em um volume grande de arquivos (uma pasta, vários discos, o computador inteiro) sem travar nem demorar horas, porque separa o processo em duas etapas: uma passada rápida e barata em tudo, e uma análise profunda só nos poucos arquivos que mereceram atenção.

## Princípio mais importante

Calcular hash SHA-256 de cada arquivo de um disco inteiro seria lento e a maior parte do trabalho seria inútil (a imensa maioria dos arquivos não tem nada de suspeito). Por isso a varredura rápida olha só os primeiros bytes de cada arquivo (praticamente instantâneo), e a análise cara (hash completo, entropia, assinatura digital, reputação) é reservada só para o que foi sinalizado. Nunca execute nenhum arquivo em nenhuma etapa.

## Quando usar

A pessoa pede algo como "escaneia minha pasta de Downloads", "faz uma varredura no meu PC inteiro", ou "quero checar todos os arquivos que eu já baixei". Se ela está falando de **um arquivo específico**, use `skills/suspicious-file-scan/SKILL.md` em vez desta.

## Processo

### 1. Combine o escopo com a pessoa

Pergunte qual pasta ou disco ela quer varrer. Algumas opções:

- Uma pasta específica (ex: `Downloads`, `Jogos`, a área de trabalho).
- Um disco inteiro (ex: `C:\` no Windows, `/` no Linux/macOS).

Avise, antes de rodar, que:
- Por padrão, pastas de sistema muito grandes e cheias de binários legítimos (`Windows`, `Program Files`, etc.) são puladas, pra não demorar horas sem ganho real. Se a pessoa quiser mesmo assim incluir tudo, isso é possível com a flag `--incluir-sistema`.
- Uma varredura de disco inteiro, mesmo pulando essas pastas, ainda pode levar alguns minutos dependendo de quantos arquivos existem.

### 2. Rode a varredura rápida

```
python3 scripts/varrer_pasta.py "<caminho>"
```

Ou, para incluir também as pastas de sistema normalmente puladas:

```
python3 scripts/varrer_pasta.py "<caminho>" --incluir-sistema
```

Isso devolve uma lista curta de arquivos sinalizados (extensão dupla, ou tipo real incompatível com a extensão), cada um já com o hash SHA-256 calculado.

### 3. Aprofunde a análise só nos arquivos sinalizados

Para cada arquivo da lista (normalmente poucos, mesmo em uma varredura grande), rode:

```
python3 scripts/analisar_arquivo.py "<caminho_do_arquivo>"
```

Isso traz entropia, data de compilação e informação de assinatura digital (para executáveis Windows).

### 4. Siga o processo normal de triagem para cada um

A partir daqui, siga os passos 3 a 6 de `skills/suspicious-file-scan/SKILL.md` (reputação do hash, avaliação dos sinais, veredito com nível de confiança) para cada arquivo sinalizado, individualmente.

### 5. Resuma o resultado geral

No final, dê um resumo único com todos os arquivos verificados: quantos foram escaneados no total, quantos foram sinalizados, e o veredito de cada um sinalizado (baixo risco aparente / risco incerto / risco alto). Não repita a explicação completa de cada passo para cada arquivo, só o resultado final de cada um.

## Lembre-se

- Nenhuma etapa executa qualquer arquivo.
- "Nenhum arquivo sinalizado" não é o mesmo que "computador 100% livre de qualquer risco": a varredura detecta um tipo específico de sinal (disfarce de extensão/tipo). Deixe isso claro no resumo final.
- Se a varredura demorar muito ou não conseguir ler alguma pasta por falta de permissão, isso é reportado no resumo da própria ferramenta: explique isso pra pessoa em vez de insistir em tentar de novo.
