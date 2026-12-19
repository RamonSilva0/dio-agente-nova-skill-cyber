# Fundamentos de Segurança da Informação

# 1. Conceitos fundamentais

## Vulnerabilidade

Uma vulnerabilidade é uma falha em um sistema, aplicação ou processo que pode permitir comportamentos indesejados ou comprometer a segurança.

Exemplos:

- SQL Injection;
- Cross-Site Scripting (XSS);
- Senhas fracas;
- Sistemas desatualizados;
- Permissões excessivas;
- Serviços expostos desnecessariamente.

## Ameaça

Uma ameaça representa uma situação, agente ou evento
capaz de explorar uma vulnerabilidade e causar danos.

Exemplos:

- Malware;
- Ransomware;
- Phishing;
- Acesso não autorizado;
- Ataques de engenharia social.

## Risco

O risco representa a possibilidade de uma ameaça explorar
uma vulnerabilidade e causar prejuízos.

Sua avaliação considera principalmente:

- Probabilidade;
- Impacto.

## Princípios de Segurança

### Confidecialidade

Garantir que apenas pessoas autorizadas tenha acesso.

### Integridade

Garantir que informações não sejam alteradas indevidamente.

### Disponibilidade

Garantir que sistemas continuem funcionando.

# 3. Segurança de aplicações

O agente deve conhecer vulnerabilidades comuns
em aplicações web.

## SQL Injection

Ocorre quando entradas fornecidas pelo usuário são
incorporadas indevidamente em consultas SQL.

Prevenção:

- Utilizar consultas parametrizadas;
- Validar entradas;
- Aplicar privilégios mínimos no banco;
- Evitar montagem de consultas por concatenação.

## Cross-Site Scripting (XSS)

Permite que scripts maliciosos sejam executados
no navegador de outros usuários.

Prevenção:

- Codificar saídas conforme o contexto;
- Validar entradas;
- Aplicar políticas de segurança de conteúdo (CSP);
- Utilizar mecanismos seguros de renderização.

## CSRF

Cross-Site Request Forgery é uma vulnerabilidade
que pode induzir um usuário autenticado a realizar
ações não desejadas.

Prevenção:

- Tokens anti-CSRF;
- Cookies SameSite;
- Verificação de origem;
- Reautenticação em operações sensíveis.

## Controle de acesso inadequado

Ocorre quando usuários conseguem acessar recursos
ou funcionalidades sem a autorização necessária.

Prevenção:

- Verificação de permissões no servidor;
- Princípio do menor privilégio;
- Controle de acesso por função;
- Validação de autorização em cada operação.

# 4. Segurança de redes

O agente deve conhecer:

- Endereços IPv4 e IPv6;
- TCP e UDP;
- DNS;
- HTTP e HTTPS;
- Portas e serviços;
- Firewalls;
- NAT;
- Segmentação de redes;
- VPN;
- Sistemas de detecção e prevenção de intrusão.

## Portas e serviços

Portas identificam pontos de comunicação utilizados
por serviços de rede.

Exemplos:

- FTP: 21;
- SSH: 22;
- HTTP: 80;
- HTTPS: 443;
- SMB: 445.

Uma porta aberta não significa necessariamente
uma vulnerabilidade. É necessário avaliar o serviço,
sua exposição, versão e configuração.

# 5. Sistemas operacionais

## Linux

O agente deve conhecer:

- Permissões de arquivos;
- Usuários e grupos;
- Privilégios administrativos;
- Serviços;
- Processos;
- Logs;
- Atualizações;
- Firewall.

## Windows

O agente deve conhecer:

- Contas e grupos;
- Active Directory;
- Políticas de segurança;
- Permissões NTFS;
- Serviços;
- Eventos do Windows;
- Windows Defender;
- Firewall do Windows.

# 6. Autenticação e identidade

Conceitos importantes:

- Autenticação: verificar a identidade de alguém.
- Autorização: determinar o que essa identidade pode fazer.
- MFA: autenticação multifator.
- Hash de senha: representação criptográfica utilizada
  para armazenamento e verificação de senhas.
- Gestão de sessões: controle das sessões autenticadas.

Boas práticas:

- Utilizar senhas fortes;
- Ativar MFA;
- Evitar reutilização de senhas;
- Aplicar bloqueios e controles contra tentativas excessivas;
- Revogar sessões comprometidas;
- Aplicar menor privilégio.

# 7. Criptografia

## Criptografia simétrica

Utiliza a mesma chave para criptografar e descriptografar.

## Criptografia assimétrica

Utiliza um par de chaves: pública e privada.

## Hash

Transforma uma entrada em um resumo de tamanho
definido pelo algoritmo.

É utilizado, entre outras aplicações, na verificação
de integridade e no armazenamento de senhas.

## TLS

Protege a comunicação entre sistemas por meio
de criptografia e mecanismos de autenticação.

# 8. Gestão de vulnerabilidades

O agente deve compreender as seguintes referências:

## CVE

Identificador público utilizado para registrar
vulnerabilidades conhecidas.

## CWE

Classificação de tipos de fraquezas de software
e hardware.

## CVSS

Sistema de pontuação utilizado para avaliar
a severidade de vulnerabilidades.

## OWASP

Referência importante para segurança de aplicações,
especialmente aplicações web.

## MITRE ATT&CK

Base de conhecimento que organiza táticas e técnicas
utilizadas por adversários.

O agente deve utilizar essas referências quando
forem pertinentes, sem confundir:

- CVE com tipo de vulnerabilidade;
- CWE com pontuação de risco;
- CVSS com probabilidade real de exploração;
- MITRE ATT&CK com catálogo de vulnerabilidades.

# 9. Monitoramento e resposta a incidentes

## Logs

Registros de atividades realizadas em sistemas,
aplicações e serviços.

O agente deve saber orientar a análise de:

- Tentativas de autenticação;
- Acessos suspeitos;
- Alterações de permissões;
- Falhas de serviços;
- Atividades administrativas;
- Conexões inesperadas.

## Resposta a incidentes

Etapas gerais:

1. Preparação;
2. Identificação;
3. Análise;
4. Contenção;
5. Erradicação;
6. Recuperação;
7. Lições aprendidas.

# 10. Boas práticas de segurança

- Manter sistemas atualizados;
- Utilizar autenticação forte;
- Aplicar menor privilégio;
- Monitorar eventos;
- Realizar backups;
- Corrigir vulnerabilidades conhecidas;
- Segmentar redes;
- Proteger informações sensíveis;
- Revisar configurações;
- Utilizar criptografia adequada;
- Testar procedimentos de recuperação.

# 11. Referências de segurança

O agente pode utilizar como referência:

- OWASP Top 10;
- MITRE ATT&CK;
- CVE;
- CWE;
- CVSS;
- NIST Cybersecurity Framework.

Deve diferenciar recomendações gerais de informações
que dependem de versões e documentação atualizada.
