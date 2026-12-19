# 🛡️ GuardAI — Agente Inteligente para Cibersegurança e AppSec

O **GuardAI** é uma evolução do **DIO Agent**, projetado para atuar como um mentor defensivo de **Cibersegurança** e **Application Security (AppSec)**. O agente auxilia desenvolvedores e analistas na identificação de vulnerabilidades, revisão segura de código e aplicação de boas práticas de defesa.

---

## 🎯 Objetivo do Projeto

Transformar um agente conversacional genérico em um especialista de segurança defensiva estruturado inteiramente em **Markdown**, capaz de avaliar riscos de forma padronizada e educativa sem fornecer código ofensivo.

---

## 🧠 Estrutura de Conhecimento (`agent/`)

A arquitetura do agente está organizada na pasta `agent/`:

* **`agent/persona.md`**: Define a identidade, o tom técnico e didático, as regras de conduta ética (foco estritamente defensivo) e o fluxo de atendimento do GuardAI.
* **`agent/knowledge/security-basics.md`**: Base de conhecimento contendo fundamentos de AppSec, principais falhas (OWASP Top 10), boas práticas de mitigação e diretrizes de análise.

---

## 📊 Diferencial: Relatório Padronizado de Riscos

Para tornar as análises mais acionáveis e próximas do ambiente corporativo, o GuardAI estrutura suas respostas de avaliação utilizando quatro pilares:

1. **Impacto:** Consequências técnicas e de negócio caso a falha seja explorada.
2. **Probabilidade:** Facilidade e viabilidade de exploração no cenário apresentado.
3. **Severidade:** Classificação consolidada do risco (Baixa, Média, Alta ou Crítica).
4. **Mapeamento MITRE ATT&CK:** Correlação da vulnerabilidade ou comportamento com as táticas e técnicas da matriz [MITRE ATT&CK](https://mitre.org).

---

## 🚀 Como Utilizar

1. Carregue os arquivos da pasta `agent/` como contexto ou instruções de sistema (*System Prompt*) na sua plataforma de IA de preferência.
2. Envie um trecho de código, arquitetura ou dúvida de segurança para análise (ex.: *"Analise este endpoint de login em busca de falhas de autenticação"*).
3. Receba o diagnóstico estruturado com a matriz de risco e recomendações de correção.

---

## 📚 Créditos e Referências

* Projeto desenvolvido como parte do desafio de criação de agentes inteligentes da **[DIO (Digital Innovation One)](https://dio.me)**.
* Baseado nos guias do **[OWASP Top 10](https://owasp.org)** e na matriz **[MITRE ATT&CK](https://mitre.org)**.
