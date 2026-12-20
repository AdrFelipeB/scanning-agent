# 🛡️ Scanning Agent

> Um agente de IA que ajuda você a decidir se um arquivo baixado da internet é seguro, sem nunca executar o arquivo.

Se você baixa muito arquivo da internet (jogos, cracks, instaladores) já deve ter visto o antivírus acusar coisa que depois se mostra inofensiva, ou pior: ignorado um alerta achando que "é só mais um falso positivo de crack". O **Scanning Agent** existe pra te ajudar a separar os dois casos com mais segurança: ele faz uma triagem estática do arquivo (sem nunca rodar ele), explica os sinais encontrados, e dá um veredito honesto, com nível de confiança, nunca uma garantia.

Este projeto nasceu como especialização do desafio DIO **"Evoluindo o DIO Agent"**, por **André Felipe Pereira Barbosa**, estudante de Sistemas de Informação na UNIMONTES. A base genérica de mentor de estudos do DIO Agent foi removida: este repositório é dedicado inteiramente a essa única especialização.

---

## 🧠 Como funciona

1. **Contexto primeiro.** O agente pergunta de onde veio o arquivo e o que o antivírus já disse, antes de qualquer conclusão.
2. **Triagem estática, sem executar nada.** Um script local ([`scripts/analisar_arquivo.py`](scripts/analisar_arquivo.py)) extrai o hash SHA-256, o tipo real do arquivo pela assinatura binária, e detecta sinais de disfarce (como extensão dupla: `jogo.jpg.exe`).
3. **Checagem de reputação.** O agente usa o hash pra buscar o arquivo em fontes públicas (como o VirusTotal), cruzando o resultado de vários motores de antivírus, não só um.
4. **Veredito com nível de confiança.** Nunca "100% seguro": o agente separa sinal real de risco de ruído comum (cracks e keygens fazem patch de binário, o que soa parecido com malware pra um antivírus genérico, sem necessariamente ser malicioso).
5. **Recomendação, não garantia.** Se o risco for incerto, a orientação é testar em uma máquina virtual isolada antes de rodar na máquina principal. Se o risco for real, o agente é direto sobre isso, mesmo que você queira "só mais uma opinião".

O princípio mais importante do projeto: **o agente nunca executa o arquivo que está analisando, e nunca orienta a ignorar ou desativar um antivírus de verdade.** Ele complementa a sua decisão, nunca a substitui.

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
│   └── suspicious-file-scan/
│       └── SKILL.md         O processo de triagem passo a passo
├── scripts/
│   └── analisar_arquivo.py  Triagem estática local: hash, tipo real, extensão dupla
└── tests/
    └── suspicious-file-scan/  Arquivos de teste e evidência real da análise
```

---

## 🔍 Testando você mesmo

A pasta [`tests/suspicious-file-scan/`](tests/suspicious-file-scan/) tem dois arquivos de teste (nenhum é malware de verdade) e a análise completa com a saída real do script em [`ANALISE.md`](tests/suspicious-file-scan/ANALISE.md):

- `Crack_Jogo_2024.jpg.exe`: nome com extensão dupla disfarçada de imagem. A triagem identifica corretamente o disfarce.
- `leia-me.txt`: arquivo de texto comum, sem nenhum alerta.

Rode você mesmo:

```
python3 scripts/analisar_arquivo.py tests/suspicious-file-scan/Crack_Jogo_2024.jpg.exe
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
