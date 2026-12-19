# dio-agente-nova-skill

# 🛡️ DIO Agent — Especialista em Cibersegurança

> Especialização do DIO Agent voltada para Segurança da Informação, análise de vulnerabilidades e desenvolvimento de práticas defensivas.

## 📌 Sobre o projeto

Este projeto consiste na evolução do DIO Agent, um agente de Inteligência Artificial desenvolvido pela DIO, por meio da criação de uma especialização em Cibersegurança.

A proposta foi transformar o agente em um mentor de Segurança da Informação, capaz de orientar estudantes na identificação de vulnerabilidades, análise de riscos, investigação de ameaças e aplicação de medidas preventivas.

A especialização foi construída utilizando arquivos Markdown, sem treinamento ou alteração do modelo de Inteligência Artificial.

Foram adicionadas instruções, conhecimentos técnicos e uma nova skill para orientar o comportamento do agente durante análises de segurança.

## 🎯 Objetivos

- Desenvolver um mentor especializado em Cibersegurança.
- Ensinar conceitos de Segurança da Informação.
- Identificar e analisar vulnerabilidades.
- Avaliar impacto, probabilidade e severidade.
- Orientar investigações de segurança.
- Recomendar medidas de mitigação e prevenção.
- Incentivar o pensamento crítico e defensivo.

## 🧠 Especialização desenvolvida

O agente foi especializado para atuar nas seguintes áreas:

| Área | Conhecimentos |
|---|---|
| Segurança de aplicações | SQL Injection, XSS, CSRF e autenticação |
| Segurança de redes | TCP/IP, DNS, portas, serviços e firewall |
| Sistemas operacionais | Linux, Windows, permissões e serviços |
| Controle de acesso | Autenticação, autorização e MFA |
| Criptografia | Hash, criptografia simétrica e assimétrica e TLS |
| Gestão de vulnerabilidades | CVE, CWE e CVSS |
| Segurança web | OWASP Top 10 e configurações seguras |
| Monitoramento | Logs, eventos e atividades suspeitas |
| Resposta a incidentes | Identificação, contenção e recuperação |

## ⚙️ Arquivos criados e modificados

### 1. Persona — `agent/persona.md`

A personalidade do agente foi ampliada para incluir uma postura de mentor de Segurança da Informação.

O agente deve compreender o cenário antes de recomendar procedimentos, considerar os riscos envolvidos e priorizar soluções defensivas.

### 2. Base de conhecimento — `agent/knowledge/security-basics.md`

Foi criada uma base de conhecimento com fundamentos de Segurança da Informação.

Entre os assuntos abordados estão:

- Vulnerabilidades, ameaças e riscos;
- Tríade CID (Confidencialidade, Integridade e Disponibilidade);
- Segurança de aplicações;
- Segurança de redes;
- Sistemas operacionais;
- Autenticação e controle de acesso;
- Criptografia;
- Gestão de vulnerabilidades;
- Monitoramento e resposta a incidentes;
- Boas práticas de segurança.

### 3. Skill — `skills/vulnerability-analysis/`

Foi desenvolvida uma nova habilidade chamada **Vulnerability Analysis**, responsável por orientar o agente durante análises de vulnerabilidades.

A skill possui dois arquivos:

- `SKILL.md`: contém as instruções e o processo que o agente deve seguir.
- `README.md`: apresenta a metodologia e funcionamento da habilidade.

O processo de análise considera:

1. Entendimento do cenário;
2. Identificação da vulnerabilidade;
3. Classificação técnica;
4. Avaliação de riscos;
5. Investigação;
6. Recomendação de correções;
7. Validação;
8. Relatório final.

### 4. Configuração do agente — `AGENTS.md`

O arquivo original foi atualizado para registrar a nova skill na tabela de habilidades e incluir a nova base de conhecimento.

Dessa maneira, o agente consegue identificar quando deve utilizar a especialização em análise de vulnerabilidades.

### 5. Documentação de skills — `skills/README.md`

A tabela de habilidades disponíveis também foi atualizada para documentar a nova especialização.

## 📊 Metodologia de análise

Uma das melhorias implementadas foi a padronização dos relatórios de segurança.

O agente deve apresentar:

| Critério | Descrição |
|---|---|
| Vulnerabilidade | Falha identificada |
| Evidências | Informações que sustentam a análise |
| Impacto | Possíveis consequências |
| Probabilidade | Possibilidade de exploração |
| Severidade | Baixa, média, alta ou crítica |
| Correção | Medidas recomendadas |
| Validação | Como verificar a correção |

O objetivo é fazer com que o agente não apenas identifique problemas, mas também explique suas consequências e como evitá-los.

## 📚 Referências de segurança

A especialização utiliza conceitos e referências reconhecidas na área:

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [CVE](https://www.cve.org/)
- [CWE](https://cwe.mitre.org/)
- [CVSS](https://www.first.org/cvss/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)

## 🏁 Conclusão

O desenvolvimento deste projeto permitiu explorar como agentes de Inteligência Artificial podem ser especializados por meio de instruções, arquivos de conhecimento e skills.

A especialização criada amplia as capacidades do DIO Agent na área de Cibersegurança, transformando-o em um mentor capaz de orientar estudantes durante análises de vulnerabilidades, avaliação de riscos e aplicação de medidas defensivas.

O principal aprendizado foi compreender que não é necessário treinar um novo modelo para desenvolver um agente especializado. A organização de conhecimentos e instruções bem definidas pode modificar significativamente a maneira como ele conduz suas tarefas.
