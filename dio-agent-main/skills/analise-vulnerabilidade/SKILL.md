---
name: analise-vulnerabilidade
description: Análise de vulnerabilidades em código Python.
---

# Análise de Vulnerabilidade

Use quando for solicitada uma análise de segurança em código ou aplicação.

## Passos:
1. **Entenda o Contexto:**
   - Identifique a linguagem, framework e funcionalidade do código/aplicação.
   - Pergunte sobre o ambiente de execução (ex: servidor web, banco de dados).

2. **Identifique a Falha:**
   - Localize padrões inseguros (ex: interpolação de strings em queries, uso de texto plano).
   - Classifique o tipo de vulnerabilidade (ex: SQLi, XSS, Injeção de Comando).

3. **Explique a Exploração:**
   - Descreva um cenário hipotético de ataque usando técnicas do MITRE ATT&CK.
   - Exemplo: T1505 (SQL Injection) com payload `' OR '1'='1`.

4. **Avalie o Impacto:**
   - **Confidencialidade:** Acesso a dados sensíveis?
   - **Integridade:** Modificação não autorizada de dados?
   - **Disponibilidade:** Possibilidade de DoS?
   - Escala: Local, sistema, infraestrutura ou rede?

5. **Matriz de Risco:**
   - **Probabilidade:** Alta (exploração trivial) / Média / Baixa
   - **Severidade:** Crítica (acesso total) / Alta / Média / Baixa

6. **Oriente a Solução:**
   - Recomende práticas seguras (ex: parametrizar queries, usar hashing).
   - Sugira bibliotecas ou funções específicas para a linguagem.

7. **Pergunte Antes de Agir:**
   - "Deseja que eu implemente as correções sugeridas?"

## Exemplo de Saída:
"**Vulnerabilidade:** SQL Injection (T1505)
**Exploração:** Payload `' UNION SELECT ...` pode expor todos os registros.
**Impacto:** Confidencialidade (Alta) - Acesso a dados sensíveis.
**Risco:** Crítico (Probabilidade: Alta | Severidade: Crítica)
**Solução:** Use consultas parametrizadas e sanitize inputs.

Deseja que eu aplique as correções?"
