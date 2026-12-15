# Fundamentos de Segurança

Este arquivo cobre conceitos essenciais de segurança da informação que você deve conhecer para realizar análises de vulnerabilidade.

## Conceitos Básicos

**Vulnerabilidade:** Fraqueza em um sistema que pode ser explorada por um atacante.
**Ameaça:** Evento ou ação que pode explorar uma vulnerabilidade (ex: atacante, malware).
**Risco:** Potencial de perda ou dano resultante de uma ameaça explorando uma vulnerabilidade.

## Tríade CIA

1. **Confidencialidade:** Proteção contra divulgação não autorizada de informações.
   - Exemplo: Senhas armazenadas em texto plano violam confidencialidade.
2. **Integridade:** Garantia de que os dados não sejam alterados sem autorização.
   - Exemplo: SQL Injection permite modificação não autorizada de dados.
3. **Disponibilidade:** Garantia de que os sistemas e dados estejam acessíveis quando necessário.
   - Exemplo: Ataque DoS compromete a disponibilidade.

## Boas Práticas

- **Validação de Entrada:** Sempre sanitize e valide inputs do usuário.
- **Príncipio do Menor Privilégio:** Conceda apenas as permissões necessárias.
- **Criptografia:** Use hashing para senhas (bcrypt) e TLS para comunicação.
- **Consultas Parametrizadas:** Evite interpolação de strings em queries.
- **Atualizações:** Mantenha bibliotecas e dependências atualizadas.
