# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Triagem de arquivo suspeito](skills/suspicious-file-scan/SKILL.md) | Analisa um arquivo baixado (sem executar) e ajuda a entender se é seguro ou um falso positivo de antivírus | "Baixei um crack e meu antivírus acusou, isso é confiável?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Triagem de arquivo suspeito**

```
Baixei um arquivo e quero saber se é seguro.
- Arquivo: [caminho do arquivo no seu computador]
- De onde veio: [site oficial, torrent, canal de crack, anexo de mensagem]
- O antivírus já disse algo? [cole o nome da detecção, se teve]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO (e, agora, sobre malware)
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── scripts/
│   └── analisar_arquivo.py Triagem estática local (hash, assinatura binária, extensão dupla)
├── tests/
│   └── suspicious-file-scan/  Arquivos de teste e evidência da análise do desafio
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 🛡️ Desafio DIO: especializando o agente em triagem de arquivos

Esta seção documenta a evolução feita no desafio **"Evoluindo o DIO Agent"**, por **André Felipe Pereira Barbosa**, estudante de Sistemas de Informação na UNIMONTES.

### A especialização escolhida

Dei ao DIO Agent a capacidade de fazer **triagem de arquivos suspeitos**: quando o estudante baixa um arquivo (jogo, crack, instalador) e quer saber se é seguro, ou quando o antivírus acusa algo e ele não sabe se é um falso positivo, o agente faz uma análise estática (sem nunca executar o arquivo), explica o que encontrou e dá uma recomendação honesta, com nível de confiança, nunca uma garantia.

Escolhi esse tema porque baixo bastante arquivo da internet, principalmente jogos, e é comum o antivírus acusar coisas que na prática são cracks fazendo patch de binário, não malware de verdade. A ideia não é "furar" o antivírus nem ensinar a ignorá-lo: é ter uma segunda camada de análise que explica o alerta com mais contexto, e que é igualmente honesta quando o risco é real.

### Arquivos criados ou alterados

| Arquivo | O que é |
|---|---|
| `skills/suspicious-file-scan/SKILL.md` | O roteiro que o agente segue: contexto, coleta de dados sem executar, checagem de reputação do hash, avaliação de sinais, veredito com nível de confiança |
| `agent/knowledge/malware-basics.md` | Conceitos de base: tipos de malware, por que cracks disparam alerta, indicador de comprometimento vs falso positivo, hash e reputação, análise estática vs dinâmica |
| `agent/persona.md` | Novo trecho "Quando o estudante traz um arquivo suspeito", reforçando que o agente nunca executa o arquivo nem orienta ignorar o antivírus |
| `AGENTS.md` | Nova linha na tabela de skills, nova entrada na base de conhecimento, e uma nova regra em "Limites e cuidados" |
| `README.md` (este arquivo) | Nova linha na tabela de skills, novo modelo de prompt, e esta seção |
| `scripts/analisar_arquivo.py` | Script de triagem estática local: hash SHA-256, tipo real pela assinatura binária, detecção de extensão dupla. Roda só localmente, sem rede e sem executar o arquivo analisado |
| `tests/suspicious-file-scan/` | Dois arquivos de teste (um disfarçado, um normal) e a análise completa com a saída real do script |

### Como rodar

1. Baixe este repositório (Git ou .zip) e abra a pasta no seu harness.
2. Peça ao agente: `Baixei um arquivo chamado tests/suspicious-file-scan/Crack_Jogo_2024.jpg.exe, ele é seguro?`
3. O agente deve seguir o processo da skill: perguntar o contexto, rodar `scripts/analisar_arquivo.py` sobre o arquivo, identificar a extensão dupla suspeita, explicar o que isso significa e orientar cautela, sem nunca executar o arquivo.
4. A análise completa, com a saída real do script nos dois arquivos de teste, está em [`tests/suspicious-file-scan/ANALISE.md`](tests/suspicious-file-scan/ANALISE.md).

### A melhoria que escolhi

Além da triagem estática básica (hash, assinatura binária, extensão dupla), coloquei explicitamente na skill e na persona o princípio de **nunca orientar a ignorar ou desativar um antivírus de verdade**. Isso parecia um risco óbvio desse tema: um agente que ajuda a "driblar" antivírus poderia, sem essa trava, acabar incentivando alguém a rodar um malware de verdade por confiar demais numa análise incompleta. Preferi deixar o agente mais conservador nesse ponto do que arriscar uma recomendação perigosa.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
