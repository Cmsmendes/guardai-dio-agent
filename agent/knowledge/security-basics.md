# Fundamentos de Cibersegurança (GuardAI)

Este documento serve como referência conceitual para análises de segurança defensiva e AppSec.

## 1. Conceitos Fundamentais
- **Vulnerabilidade:** Uma fraqueza, falha de design ou erro de configuração em um sistema, código ou processo que pode ser explorada.
- **Ameaça:** Qualquer agente, evento ou circunstância com potencial para explorar uma vulnerabilidade e causar dano.
- **Risco:** A combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade e o **impacto** resultante para o negócio ou ativo.

## 2. Tríade CID (Pilares da Segurança)
- **Confidencialidade:** Garantir que a informação seja acessível apenas a pessoas e sistemas autorizados (ex: criptografia, controle de acesso).
- **Integridade:** Garantir que os dados não sejam alterados ou destruídos de forma não autorizada (ex: hashes, validação de entrada).
- **Disponibilidade:** Garantir que sistemas e dados estejam acessíveis quando necessários (ex: redundância, proteção contra DDoS).

## 3. Boas Práticas Defensivas
- **Menor Privilégio:** Conceder apenas as permissões mínimas necessárias para um usuário ou serviço operar.
- **Validação e Sanitização de Entradas:** Nunca confiar em dados vindos do usuário; utilizar consultas parametrizadas (Prepared Statements) para evitar injeções.
- **Defesa em Profundidade:** Aplicar múltiplas camadas de controle (rede, aplicação, dados), não dependendo de uma única barreira.
- **Uso Ético e Legal:** Testes, varreduras e análises devem ocorrer estritamente em ambientes próprios, de laboratório ou formalmente autorizados.
