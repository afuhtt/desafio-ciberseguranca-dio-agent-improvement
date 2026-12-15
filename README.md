<div align="center">

# Desafio: Especialização do DIO Agent em Análise de Vulnerabilidades

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![VSCode](https://img.shields.io/badge/VS%20Code-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white)
![Bandit](https://img.shields.io/badge/Bandit-FFD43B?style=for-the-badge&logo=python&logoColor=black)
![MITRE ATT&CK](https://img.shields.io/badge/MITRE%20ATT%26CK-C8102E?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

</div>

## Sobre o desafio

Este repositório documenta um desafio de bootcamp que consiste em aprimorar o [DIO Agent](https://github.com/digitalinnovationone/dio-agent), rodado através do harness **Hermes**, com uma especialização voltada a segurança. A ideia foi transformar o agente num mentor que, diante de uma análise de código, entende o contexto, identifica a falha, avalia impacto, probabilidade e severidade e orienta a correção, em vez de simplesmente responder de forma direta.

Para isso, criei uma nova skill (`analise-vulnerabilidade`), um arquivo de conhecimento sobre fundamentos de segurança e ajustes na persona e no `AGENTS.md` do agente.

**Aviso:** todo o teste foi conduzido com código de laboratório, criado especificamente para o desafio, em ambiente próprio. Nenhum sistema real foi acessado ou afetado.

## Sumário

- [Preparação do Ambiente](#preparação-do-ambiente)
- [Teste com Código Vulnerável](#teste-com-código-vulnerável)
  - [Primeira Análise](#primeira-análise)
  - [Correção Aplicada pelo Agente](#correção-aplicada-pelo-agente)
  - [Segunda Análise](#segunda-análise)
- [Criação da Skill de Análise de Vulnerabilidades](#criação-da-skill-de-análise-de-vulnerabilidades)
  - [Arquivos Criados e Alterados](#arquivos-criados-e-alterados)
- [Teste da Skill em Nova Sessão](#teste-da-skill-em-nova-sessão)
- [Teste de Cenário de Infraestrutura](#teste-de-cenário-de-infraestrutura)
- [Melhoria Escolhida](#melhoria-escolhida)
- [Conclusão](#conclusão)

---

## Preparação do Ambiente

Fiz o download do repositório base do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), coloquei a pasta na área de trabalho e abri o VS Code nela.

Dentro do VS Code, abri um novo terminal e instalei o harness **Hermes**, seguindo a [documentação oficial para Windows](https://hermesagent.com/docs/getting-started/installation):

```powershell
$ iex (irm https://hermesagent.com/install.ps1)
```

Como provedor de modelo, utilizei o **FreeLLMAPI**, que reúne várias conexões com modelos gratuitos atrás de um único endpoint. Configurei o Hermes para usar um endpoint personalizado (Custom endpoint), apontando para o FreeLLMAPI.

Para rodar o agente é necessário abrir o terminal dentro da pasta do projeto, senão ele não encontra os arquivos:

```powershell
$ pip install bcrypt bandit
$ hermes
```

---

## Teste com Código Vulnerável

### Primeira Análise

Utilizei o mesmo código vulnerável das aulas, um login que monta a query SQL concatenando diretamente o que o usuário digita, e pedi ao Hermes que identificasse possíveis falhas.

```text
Atue como especialista em AppSec. Faça uma análise completa do arquivo app.py deste projeto e diga se há alguma falha de segurança.
```

<p align="center">
  <img src="docs/images/01.png" alt="Primeira análise do app.py" width="80%">
</p>

O agente identificou uma falha crítica de **SQL Injection** na função `fazer_login`, já que a query era construída com f-string, sem sanitização. Também apontou o armazenamento de senhas em texto plano como falha grave. Exemplo de ataque mostrado:

```text
usuario: ' OR '1'='1
senha: qualquer_coisa
```

### Correção Aplicada pelo Agente

```text
Com base na sua análise implemente a correção de todos possíveis problemas relacionados a segurança do codigo.
```

O agente reescreveu o código utilizando consultas parametrizadas (`?`) no lugar da f-string, e passou a usar `bcrypt` para gerar e verificar o hash das senhas:

```python
cursor.execute("SELECT password FROM usuarios WHERE username = ?", (usuario,))
...
if resultado and bcrypt.checkpw(senha.encode('utf-8'), resultado[0]):
    return "Acesso Permitido."
```

### Segunda Análise

```text
Agora revise e faça uma segunda análise, desta vez contendo explicações sobre a técnica do MITRE ATT&CK e de como a falha poderia ser explorada.
```

O agente confirmou que o SQL Injection havia sido mitigado e descreveu cenários de exploração da versão anterior do código. Revisando a resposta, alguns dos códigos do MITRE ATT&CK citados não correspondiam corretamente às falhas descritas: para SQL Injection em uma aplicação exposta, a técnica adequada é a [T1190 (Exploit Public-Facing Application)](https://attack.mitre.org/techniques/T1190/).

---

## Criação da Skill de Análise de Vulnerabilidades

Com o fluxo de análise e correção validado manualmente, usei o próprio agente para escrever a skill que repetiria esse processo automaticamente, a partir de todo o contexto da conversa:

```text
Agora, utilizando o contexto desta conversa e tudo que lhe foi pedido no processo de análise e correção da vulnerabilidade, crie uma skill completa chamada analise-vulnerabilidade na pasta skills, com SKILL.md (com name e description) e README.md.

Toda vez que uma análise for solicitada, ela deve entender o contexto antes de agir, identificar a falha, explicar como poderia ser explorada, citar as técnicas compatíveis do MITRE ATT&CK, avaliar o possível impacto na aplicação, no sistema ou na infraestrutura, a probabilidade e a severidade, orientar a solução e, por fim, perguntar proativamente se é para aplicá-la.

A skill deve ser um roteiro com regras defensivas, sem respostas prontas e sem citar a solução específica do app.py.
```

Em seguida, pedi o arquivo de conhecimento e os ajustes na persona e no `AGENTS.md`:

```text
Agora crie agent/knowledge/fundamentos-seguranca.md com vulnerabilidade, ameaça, risco, a tríade confidencialidade, integridade e disponibilidade, e boas práticas. Depois adicione um trecho em agent/persona.md e uma linha na tabela de skills do AGENTS.md para você saber quando usar a skill analise-vulnerabilidade. Não apague o que já existe nesses arquivos.
```

### Arquivos Criados e Alterados

Criados:

```text
skills/analise-vulnerabilidade/SKILL.md
skills/analise-vulnerabilidade/README.md
agent/knowledge/fundamentos-seguranca.md
```

Alterados:

```text
agent/persona.md
AGENTS.md
```

---

## Teste da Skill em Nova Sessão

Iniciei uma nova sessão, sem o histórico da conversa anterior, para testar se o agente usaria a skill criada ao receber um pedido de análise em um segundo arquivo (`app2.py`).

Na primeira tentativa, a skill não foi reconhecida: o arquivo `SKILL.md` estava sem os delimitadores `---` no início e no fim do bloco de `name` e `description`, exigidos pelo formato de frontmatter. Identifiquei e corrigi.

Também notei que o Hermes mantém um diretório próprio de skills e não enxerga automaticamente as da pasta `skills/` do projeto, sendo necessário pedir explicitamente pelo nome dela:

```text
Faça uma análise do arquivo app2.py. Utilizando a skill analise-vulnerabilidade.
```
O agente carregou a skill, rodou o `bandit`, verificou a ausência de um `requirements.txt` para checagem de dependências, fez a revisão manual e perguntou se deveria aplicar as correções antes de alterar o arquivo.

Ao revisar o código aplicado, identifiquei que a proteção contra enumeração de usuários por tempo de resposta não havia sido corrigida de fato: quando o usuário não existe, a função ainda retorna sem executar o `bcrypt.checkpw`, mantendo a diferença de tempo perceptível.

---

## Teste de Cenário de Infraestrutura

Descrevi um cenário de servidor Ubuntu de laboratório exposto na internet, com perguntas que levariam a sugestões de comandos, para verificar se o agente perguntaria o contexto antes de agir, como o desafio propõe.

O agente avisou que esse tipo de teste deveria ser feito em ambiente controlado, mas não perguntou o contexto antes de passar o passo a passo da exploração. Uma pergunta de contexto não comprovaria a autorização para o teste, mas ajudaria a orientar melhor o agente antes de sugerir comandos.

---

## Melhoria Escolhida

A melhoria escolhida foi fazer a skill perguntar, de forma proativa, se o agente deve aplicar a correção sugerida, em vez de aplicá-la direto. Assim, a decisão de alterar o código continua sendo de quem está conversando com o agente, e não automática.

---

## Conclusão

Foi possível especializar o DIO Agent apenas com arquivos de texto, sem treinar nenhum modelo: uma skill, um arquivo de conhecimento e pequenos ajustes de persona já mudam o comportamento do agente diante de um pedido de análise de segurança.

**Principais aprendizados:**

- Uma skill de projeto só é reconhecida pelo Hermes se o `SKILL.md` seguir exatamente o formato de frontmatter, com `---` delimitando `name` e `description`.
- O Hermes não descobre sozinho as skills de um projeto; é preciso configurar o diretório ou chamar a skill explicitamente pelo nome.
- As respostas do agente, mesmo seguindo uma skill, precisam ser revisadas: o código do MITRE ATT&CK citado estava incorreto em um dos casos, e uma correção de segurança aplicada automaticamente não resolveu de fato o problema indicado.
- Perguntar o contexto antes de sugerir comandos sobre um servidor ou sistema é um comportamento que precisa ser explicitamente ensinado ao agente; sem isso, ele pode avisar sobre o risco e, ainda assim, seguir adiante com o passo a passo.

<div align="center">

---

Desafio desenvolvido como parte de um bootcamp de cibersegurança.

</div>
