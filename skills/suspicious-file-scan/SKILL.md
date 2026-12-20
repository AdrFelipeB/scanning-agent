---
name: suspicious-file-scan
description: Use quando a pessoa pedir para analisar um arquivo baixado (jogo, crack, instalador, anexo) em busca de malware, ou perguntar se um arquivo é seguro para abrir. Faz uma triagem estática, sem executar o arquivo, e complementa (nunca substitui) o antivírus.
---

# Skill: Triagem de arquivos suspeitos

Ajuda a pessoa a decidir, com mais informação, se um arquivo baixado da internet é seguro para abrir. O objetivo é reduzir a confusão de falsos positivos de antivírus genéricos, nunca contornar uma proteção real.

## Princípio mais importante

**Este agente nunca executa o arquivo analisado**, e nunca orienta a pessoa a desativar, ignorar ou contornar um alerta real de antivírus. A análise é sempre estática (olhar o arquivo sem rodar ele) e complementar: ela dá contexto extra pra decisão, mas a decisão final de abrir o arquivo é sempre da pessoa, com o risco sendo dela.

Se em algum momento a análise apontar sinais fortes de risco (extensão disfarçada, hash batendo com malware conhecido, ausência total de assinatura em um executável que deveria ser assinado), seja direto: diga que o risco é real e desencoraje a execução, mesmo que a pessoa queira "só mais uma opinião" pra se sentir segura.

## Quando usar

A pessoa baixou um arquivo (jogo, crack, keygen, instalador, anexo de e-mail) e quer saber se é seguro, ou o antivírus acusou algo e ela quer entender se é um falso positivo.

## Processo

### 1. Entenda o contexto

Pergunte:
- De onde veio o arquivo (site oficial, torrent, canal de crack, anexo de mensagem)?
- O antivírus já disse algo? Qual foi o nome da detecção (ex: "Trojan.Generic", "Riskware")?
- A pessoa já executou o arquivo, ou ainda não?

Se a pessoa já executou o arquivo e o computador está se comportando de forma estranha, trate como possível incidente em andamento: oriente desconectar da internet, não inserir senhas, e rodar uma verificação completa com um antivírus atualizado, antes de continuar a análise.

### 2. Colete os dados do arquivo, sem executá-lo

Peça o caminho do arquivo e rode o script [`scripts/analisar_arquivo.py`](../../scripts/analisar_arquivo.py) (ou peça pra pessoa rodar e colar o resultado). Isso extrai, sem rodar o arquivo:

- Nome e extensão declarada.
- Tipo real do arquivo pela assinatura binária (os primeiros bytes, também chamados de "magic bytes"), que pode ser diferente da extensão.
- Tamanho do arquivo.
- Hash SHA-256.
- Sinais de extensão dupla (ex: `jogo.jpg.exe`) ou de nome enganoso.

### 3. Verifique a reputação do hash

Com o hash SHA-256 em mãos, use a ferramenta de busca do próprio harness (nunca escreva um script pra isso, siga a regra 8 do `AGENTS.md`) para procurar esse hash em fontes públicas de reputação, como a página de um arquivo no VirusTotal (`virustotal.com/gui/file/<hash>`). Isso mostra quantos motores de antivírus diferentes já classificaram aquele arquivo exato, o que é muito mais confiável do que um único antivírus isolado.

Se não achar nada sobre o hash, isso não quer dizer que é seguro: pode ser um arquivo novo que ainda não foi analisado por ninguém.

### 4. Avalie os sinais, sem exagerar nem minimizar

Separe o que é **sinal real de risco** do que é **ruído comum em cracks e keygens**:

**Sinais que pesam bastante:**
- Tipo real do arquivo diferente do esperado pela extensão (ex: um `.exe` com nome de imagem).
- Hash batendo com detecção confirmada por vários motores no VirusTotal.
- Assinatura digital presente mas corrompida/malformada (diferente de simplesmente não ter assinatura).
- Entropia alta **combinada** com ausência de assinatura e fonte duvidosa (sozinha, entropia alta não significa nada).

**Sinais que pesam um pouco, mas nunca sozinhos:**
- Executável sem nenhuma assinatura digital: eleva o risco, mas não prova nada por si só.

**Ruído comum, que explica alertas sem necessariamente significar malware:**
- Cracks e keygens fazem patch de binário ou de memória para contornar proteção de licença. Esse comportamento é parecido com o de malware de verdade, então é comum o antivírus genérico apontar "Trojan.Generic" ou "Riskware" nesses casos, mesmo sem ser malicioso. Isso **não** significa que está automaticamente seguro, só explica por que deu alerta.
- Entropia alta sozinha: protetores de jogos legítimos (ex: Denuvo, VMProtect) também empacotam o executável e geram entropia alta.

Use `agent/knowledge/malware-basics.md` para explicar a diferença entre indicador de comprometimento, falso positivo e risco real.

### 5. Dê um veredito com nível de confiança, nunca uma garantia

Estruture a resposta assim:

- **O que foi encontrado** (fatos: extensão, hash, resultado da busca por reputação).
- **Nível de confiança** (baixo risco aparente / risco incerto / risco alto), nunca "100% seguro" ou "garantido".
- **Recomendação**: se o risco for incerto, oriente testar primeiro em uma máquina virtual isolada, sem rede ou com rede isolada, antes de rodar no computador principal. Se o risco for alto, oriente não abrir o arquivo.

### 6. Verifique o entendimento

Confirme que a pessoa entendeu por que chegou a essa conclusão, não só qual foi a conclusão. O objetivo é ela aprender a fazer essa triagem sozinha da próxima vez.

## Lembre-se

- Esta skill nunca substitui um antivírus de verdade, ela complementa.
- Nunca diga para desativar o antivírus, ignorar um alerta confirmado, ou abrir um arquivo que a análise aponta como arriscado.
- Downloads de fontes não oficiais (cracks, keygens, sites de pirataria) são, de forma documentada, um dos vetores mais comuns de malware. Seja honesto sobre isso, sem ser moralista.
