# Skill de Análise de Vulnerabilidade

Esta skill realiza análises completas de segurança em código e aplicações, seguindo um roteiro estruturado baseado em práticas de AppSec e no framework MITRE ATT&CK.

## Funcionalidades:
- Identificação proativa de vulnerabilidades comuns (SQLi, XSS, Injeção de Comando, etc.)
- Explicação de técnicas de exploração com referências ao MITRE ATT&CK
- Avaliação de impacto em CIA Triad (Confidencialidade, Integridade, Disponibilidade)
- Matriz de risco (Probabilidade x Severidade)
- Orientações de correção específicas para a linguagem/framework
- Confirmação antes de aplicar qualquer alteração

## Como Usar:
1. Solicite uma análise de segurança para um arquivo ou funcionalidade específica.
2. A skill fará perguntas para entender o contexto antes de proceder.
3. Receba um relatório detalhado com:
   - Cenário de exploração hipotético
   - Impacto potencial
   - Recomendações de mitigação
4. Confirme se deseja que as correções sejam implementadas.

## Exemplo de Uso:
**Entrada:**
"Analise o arquivo `app.py` em busca de vulnerabilidades."

**Saída:**
"**Vulnerabilidade detectada:** Armazenamento de senhas em texto plano (T1552.001).
**Exploração:** Um atacante com acesso ao banco poderia usar as credenciais diretamente.
**Impacto:** Confidencialidade (Crítica) - Exposição de dados sensíveis.
**Risco:** Alto (Probabilidade: Alta | Severidade: Crítica)
**Solução:** Implemente hashing com bcrypt para todas as senhas.

Deseja que eu aplique as correções?" 
