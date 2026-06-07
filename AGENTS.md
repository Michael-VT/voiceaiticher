# AGENTS.md — voiceaiticher

Este projeto é um tutor de voz com IA para **português europeu (PT-PT)**, focado em falantes de russo.

## Princípios principais
- Foco em fala conversacional, compreensão auditiva e pronúncia (não gramática por si só).
- Situações reais da vida em Portugal.
- Interface, diário e explicações **em russo**.
- Prática principalmente em português europeu (imersão).
- O LLM deve conhecer os erros típicos de falantes de russo (R, redução vocálica, preposições, ser/estar, tu, falsos amigos, etc.).
- Tudo deve ser gratuito e, idealmente, local (funcionar também em MacBooks antigos).

## Estado atual
Ver `README.md` (inglês), `README.RU.md` (russo) e `README.PT.md` (português europeu).

## Como trabalhar com o código
- Cliente: principalmente `client/` (atualmente protótipo HTML simples + planeado Vite/Svelte).
- Servidor: `server/` em FastAPI + Ollama + Piper + Whisper (modelos CAMÕES).
- Cenários: `server/data/scenarios/*.json` (com campos em PT e RU + `common_russian_mistakes`).

## Regras importantes ao fazer alterações
1. Nunca sugerir estilo Duolingo / LingoLeo.
2. Pensar sempre no aluno falante de russo (interferência L1 Russian).
3. Preferir modelos leves (Piper para TTS, modelos pequenos do Ollama, Whisper + CAMÕES).
4. O diário de progresso (listening + pronunciation) é uma das funcionalidades centrais.
5. Os cenários devem ser autênticos para Portugal (não Brasil).

## Links úteis (do plano)
- CAMÕES (ASR para EP): https://huggingface.co/collections/inesc-id/asr-for-european-portuguese
- Voz Piper pt_PT: rhasspy/piper-voices (tugão)
- Exemplos de projetos abertos: Discute, etc.

Se fores um agente — lê primeiro o README relevante (de acordo com o idioma) e o plano atualizado em `docs/PLAN.ru.md` (ou `docs/PLAN.md`).
