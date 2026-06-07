# voiceaiticher

**Professor de Voz com IA para Português Europeu (PT-PT)**

Um tutor de IA gratuito, local-first e focado na voz, especializado no **português europeu conversacional real** — compreensão auditiva e pronúncia correta. Desenvolvido principalmente para falantes de russo.

> [English version](./README.md) • [Русская версия (Russian)](./README.RU.md)

## O que é isto?

A maioria das aplicações de línguas é fraca no ensino do **português europeu falado** (Portugal), especialmente na compreensão de fala rápida e reduzida e na produção de uma pronúncia natural.

O `voiceaiticher` resolve isto permitindo que **fales e ouças** em situações quotidianas realistas em Portugal (pastelaria, metro, conversa com vizinhos, farmácia, restaurante, etc.), com:

- Prática em voz
- Feedback suave sobre pronúncia e compreensão auditiva
- Um diário pessoal de progresso
- Suporte para falantes de russo (notas sobre interferência do russo, explicações em russo quando necessário)
- Totalmente gratuito e executável no teu próprio hardware (incluindo MacBooks mais antigos)

## Estado atual (protótipo inicial)

- Protótipo funcional de PWA no navegador (`client/index.html`) com reconhecimento de fala em `pt-PT` e conversas simuladas.
- Estrutura básica de backend em Python (FastAPI).
- Sistema de cenários com campos em português + russo + erros comuns de falantes de russo.
- Planos e documentação interna em `docs/`.

O ciclo de voz local completo (Whisper/CAMÕES + Ollama + Piper TTS) e o bot do Telegram estão em desenvolvimento ativo.

## Funcionalidades principais (planeadas e em desenvolvimento)

- **Diálogos em voz** em situações autênticas de português europeu
- Feedback com consciência de **falantes de russo** (fonética, gramática, vocabulário)
- **Diário de progresso** que acompanha a melhoria na compreensão auditiva e pronúncia
- Nível inicial adaptativo (ajuda pessoas com certificado B1–B2 mas nível oral A1–A2)
- **Duas interfaces**:
  - PWA rico para smartphone (melhor experiência visual + diário detalhado)
  - Bot do Telegram (a forma mais simples de enviar e receber mensagens de voz)
- 100% gratuito / modelos abertos, executável localmente no teu Mac

## Como experimentar o protótipo atual (forma mais rápida)

1. Abre `client/index.html` diretamente no **Google Chrome** (melhor suporte para `pt-PT`).
2. Ou serve-o localmente:
   ```bash
   cd client
   python -m http.server 8080
   ```
   Depois abre http://localhost:8080

O protótipo já demonstra:
- Seleção de cenários em russo
- Entrada de voz com reconhecimento de português europeu
- Respostas do professor + dicas em russo sobre erros típicos de falantes de russo

## Configuração local completa (futuro / quando o backend estiver pronto)

### Requisitos
- macOS (testado em Monterey 12.7.6 e Sequoia 15.7.7)
- Python 3.10+
- [Ollama](https://ollama.com) (para o LLM)

### Download único de modelos (exemplo)
```bash
# LLM
ollama pull qwen2.5:3b-instruct
```

### Executar o servidor
```bash
cd server
pip install -r requirements.txt
python -m app.main
```

O mesmo backend servirá tanto a PWA como o futuro bot do Telegram.

## Estrutura do projeto

```
voiceaiticher/
├── README.md           # Inglês (principal)
├── README.RU.md        # Russo
├── README.PT.md        # Português europeu (este ficheiro)
├── .gitignore
├── client/             # Protótipo PWA / frontend
│   └── index.html
├── server/             # Backend em Python (FastAPI)
│   ├── app/
│   └── data/scenarios/ # Definições de cenários (PT + RU + erros comuns)
├── tests/              # Testes (pytest)
├── docs/               # Planos internos (geralmente ignorados pelo git)
└── AGENTS.md           # Instruções para contribuidores e agentes de IA
```

## Testes

```bash
pip install -r requirements.txt -r requirements-dev.txt
pytest tests/ -v
```

Ver `tests/README.md` para detalhes.

## Bot do Telegram

Planeado como interface de primeira classe. O bot usará **exatamente o mesmo backend** que a aplicação web:

- Envias uma mensagem de voz no Telegram
- O bot processa-a com STT afinado para português europeu (CAMÕES + Whisper)
- O LLM responde no personagem (com suporte a falantes de russo)
- Recebes uma resposta em voz gerada pelo Piper (voz pt_PT-tugão)

Isto torna a prática diária extremamente conveniente.

## Contribuições e Roadmap

Planos detalhados (internos):
- Inglês: `docs/PLAN.md`
- Russo: `docs/PLAN.ru.md`

Fases principais de desenvolvimento:
1. Ciclo de voz local funcional (PWA + backend)
2. Vários cenários realistas + feedback em russo
3. Teste de colocação + diário de progresso detalhado
4. Gamificação e polimento
5. Bot do Telegram
6. Instalação simples com um comando para utilizadores de Mac

## Licença

Modelos abertos + ferramentas abertas. O objetivo é uso pessoal completamente gratuito.

---

**Objetivo principal:** ajudar falantes de russo a falar e compreender realmente o português europeu na vida real — através da voz, em contexto, com progresso mensurável.

Se queres praticar conversas reais em português em vez de apenas estudar gramática — este projeto é para ti.