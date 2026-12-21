# DIO Agent — Especialização em Cibersegurança

Este repositório apresenta a evolução do **[DIO Agent](https://github.com/digitalinnovationone/dio-agent)** com foco em **Análise de Vulnerabilidades e Cibersegurança**, permitindo que o agente atue como um mentor de segurança que entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção antes de sugerir comandos ou respostas prontas.

---

## 🎯 Especialização Criada

Foi adicionada a skill **`vulnerability-analysis`**, voltada para:
- Identificar falhas de segurança em códigos e cenários de infraestrutura.
- Perguntar o contexto do ambiente antes de agir.
- Classificar riscos com base em **Impacto**, **Probabilidade** e **Severidade**.
- Recomendar correções defensivas e boas práticas (com referência ao MITRE ATT&CK quando aplicável).

---

## 📂 Arquivos Criados / Alterados

- `skills/vulnerability-analysis/SKILL.md`: Roteiro de instruções seguido pelo agente.
- `skills/vulnerability-analysis/README.md`: Explicação da skill para humanos.
- `agent/knowledge/security-basics.md`: Base de conhecimento (vulnerabilidade, ameaça, risco, tríade CID e boas práticas).
- `agent/persona.md`: Ajuste de persona para adotar postura consultiva e defensiva de AppSec.
- `AGENTS.md`: Tabela de skills atualizada com a nova habilidade `vulnerability-analysis`.
- `app.py`: Exemplo de código vulnerável a SQL Injection para validação da análise e versão corrigida com consulta parametrizada.

---

## 🚀 Como Rodar no Harness (Hermes)

1. Instale o **Hermes** seguindo a documentação do repositório base (`dio-agent`).
2. Clone este repositório:
   ```bash
   git clone [https://github.com/AlexRodriguesDev/dio-agent-cybersecurity.git](https://github.com/AlexRodriguesDev/dio-agent-cybersecurity.git)
   cd dio-agent-cybersecurity
