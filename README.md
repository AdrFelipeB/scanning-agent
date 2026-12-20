# 🛡️ Scanning Agent

> Um agente de IA que ajuda você a decidir se um arquivo baixado da internet é seguro, sem nunca executar o arquivo.

Se você baixa muito arquivo da internet (jogos, cracks, instaladores) já deve ter visto o antivírus acusar coisa que depois se mostra inofensiva, ou pior: ignorado um alerta achando que "é só mais um falso positivo de crack". O **Scanning Agent** existe pra te ajudar a separar os dois casos com mais segurança: ele faz uma triagem estática do arquivo (sem nunca rodar ele), explica os sinais encontrados, e dá um veredito honesto, com nível de confiança, nunca uma garantia.

Este projeto nasceu como especialização do desafio DIO **"Evoluindo o DIO Agent"**, por **André Felipe Pereira Barbosa**, estudante de Sistemas de Informação na UNIMONTES. A base genérica de mentor de estudos do DIO Agent foi removida: este repositório é dedicado inteiramente a essa única especialização.

---

## 🧠 Como funciona

1. **Contexto primeiro.** O agente pergunta de onde veio o arquivo e o que o antivírus já disse, antes de qualquer conclusão.
2. **Triagem estática, sem executar nada.** Um script local ([`scripts/analisar_arquivo.py`](scripts/analisar_arquivo.py)) extrai o hash SHA-256, o tipo real do arquivo pela assinatura binária, a entropia (indício de empacotamento/criptografia) e, em executáveis Windows, a data de compilação e a presença de assinatura digital (Authenticode).
3. **Checagem de reputação.** O agente usa o hash pra buscar o arquivo em fontes públicas (como o VirusTotal), cruzando o resultado de vários motores de antivírus, não só um.
4. **Veredito com nível de confiança.** Nunca "100% seguro": o agente separa sinal real de risco de ruído comum (cracks e keygens fazem patch de binário, o que soa parecido com malware pra um antivírus genérico, sem necessariamente ser malicioso).
5. **Recomendação, não garantia.** Se o risco for incerto, a orientação é testar em uma máquina virtual isolada antes de rodar na máquina principal. Se o risco for real, o agente é direto sobre isso, mesmo que você queira "só mais uma opinião".

O princípio mais importante do projeto: **o agente nunca executa o arquivo que está analisando, e nunca orienta a ignorar ou desativar um antivírus de verdade.** Ele complementa a sua decisão, nunca a substitui.

### Também dá pra escanear uma pasta inteira, ou o computador todo

Além de analisar um arquivo por vez, o agente consegue varrer um volume grande de arquivos de uma vez (uma pasta, ou um disco inteiro) com [`scripts/varrer_pasta.py`](scripts/varrer_pasta.py). Em vez de calcular o hash completo de cada arquivo (o que seria lento demais num disco inteiro), essa varredura faz uma passada rápida olhando só os primeiros bytes de cada arquivo, e aprofunda a análise (hash, entropia, assinatura) só nos poucos arquivos que forem sinalizados. Veja a skill [`skills/full-scan/SKILL.md`](skills/full-scan/SKILL.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Este projeto segue o padrão aberto `AGENTS.md`, compatível com vários harnesses de agente de IA (Claude Code, Google Antigravity, entre outros). Instale o de sua preferência.

### 2️⃣ Baixe o repositório e abra no harness

```
git clone https://github.com/AdrFelipeB/scanning-agent.git
```

Abra a pasta `scanning-agent` no seu harness. Ele lê o `AGENTS.md` (ou o `CLAUDE.md`, que aponta pra ele) automaticamente.

### 3️⃣ Converse

Descreva o arquivo que você quer analisar:

```
Baixei um arquivo chamado [nome do arquivo] de [onde você baixou].
O antivírus [disse algo / não disse nada].
Ele é seguro?
```

Ou peça uma varredura completa:

```
Faz uma varredura completa na minha pasta de Downloads.
```

```
Quero escanear meu computador inteiro em busca de arquivo suspeito.
```

---

## 🗂️ Estrutura do repositório

```
.
├── AGENTS.md                Define quem é o agente, como se comporta e quais skills usa
├── CLAUDE.md                Aponta para o AGENTS.md (compatibilidade com Claude Code)
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/
│       └── malware-basics.md  Tipos de malware, falso positivo vs risco real, hash e reputação
├── skills/
│   ├── README.md
│   ├── suspicious-file-scan/
│   │   └── SKILL.md         O processo de triagem de um arquivo, passo a passo
│   └── full-scan/
│       └── SKILL.md         O processo de varredura em pasta/disco inteiro
├── scripts/
│   ├── analisar_arquivo.py  Análise profunda de um arquivo: hash, entropia, assinatura digital
│   └── varrer_pasta.py      Varredura rápida de uma pasta/disco inteiro
└── tests/
    ├── suspicious-file-scan/  Testes da análise de arquivo único, com evidência real
    └── varredura-lote/        Testes da varredura em lote, com evidência real
```

---

## 🔍 Testando você mesmo

**Análise de um arquivo:** a pasta [`tests/suspicious-file-scan/`](tests/suspicious-file-scan/) tem arquivos de teste (nenhum é malware de verdade) e a evidência real em [`ANALISE.md`](tests/suspicious-file-scan/ANALISE.md):

```
python3 scripts/analisar_arquivo.py tests/suspicious-file-scan/Crack_Jogo_2024.jpg.exe
```

**Varredura em lote:** a pasta [`tests/varredura-lote/`](tests/varredura-lote/) tem uma estrutura de teste com arquivos normais, um disfarçado e dois executáveis sintéticos (um sem assinatura, outro com um bloco de assinatura simulado), com a evidência real em [`VARREDURA.md`](tests/varredura-lote/VARREDURA.md):

```
python3 scripts/varrer_pasta.py tests/varredura-lote
```

---

## ⚠️ Limites, de propósito

- O agente **nunca executa** o arquivo analisado, nem em sandbox própria. A análise é sempre estática.
- O agente **nunca** orienta a desativar, ignorar ou contornar um alerta real de antivírus.
- Nenhuma triagem aqui, ou em qualquer ferramenta, garante 100% de segurança. O objetivo é dar mais informação pra sua decisão, não tirar a responsabilidade dela.
- Downloads de fontes não oficiais (cracks, keygens, sites de pirataria) são, de forma documentada, um dos vetores mais comuns de malware. O agente é honesto sobre isso, sem ser moralista.

---

## 💬 Sobre este projeto

O Scanning Agent é uma especialização de propósito único: ajudar quem baixa muito arquivo da internet a tomar decisões mais seguras, com uma segunda camada de análise honesta, sem nunca executar o que está sendo analisado.
