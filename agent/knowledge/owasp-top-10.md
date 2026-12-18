# OWASP Top 10 (Principais Riscos de Segurança em Aplicações Web)

O **OWASP Top 10** é o padrão de referência mundial criado pela fundação OWASP *(Open Web Application Security Project)* que lista os dez riscos mais críticos de segurança em aplicações web e APIs.

---

## A01: Broken Access Control (Quebra de Controle de Acesso)
Ocorre quando a aplicação não verifica adequadamente se o usuário tem permissão para executar uma ação ou acessar determinado recurso.
- **Exemplo:** Alterar o ID na URL (`/perfil?id=102`) para visualizar ou editar dados de outro usuário (IDOR).
- **Prevenção:** Negar acesso por padrão, validar permissões no servidor a cada requisição e aplicar o princípio do menor privilégio.

## A02: Cryptographic Failures (Falhas Criptográficas)
Relacionada à exposição de dados sensíveis (senhas, cartões, tokens, dados pessoais) por falta de criptografia ou uso de algoritmos fracos/obsoletos.
- **Exemplo:** Armazenar senhas em texto plano, usar MD5/SHA-1 sem *salt* ou trafegar dados sem HTTPS (TLS).
- **Prevenção:** Usar TLS em todas as conexões, armazenar senhas com *hashes* modernos e lentos (`Argon2id`, `bcrypt`, `PBKDF2`) e nunca salvar chaves secretas no código-fonte.

## A03: Injection (Injeção)
Acontece quando dados não confiáveis enviados pelo usuário são interpretados como comandos ou consultas pelo sistema.
- **Exemplo:** SQL Injection (`SELECT * FROM users WHERE user = '$input'`), Command Injection ou NoSQL Injection.
- **Prevenção:** Utilizar *queries* parametrizadas (*Prepared Statements*), ORMs seguros e validar/sanitizar todas as entradas de dados.

## A04: Insecure Design (Design Inseguro)
Falhas estruturais na arquitetura e na regra de negócio antes mesmo da escrita do código, causadas pela ausência de modelagem de ameaças.
- **Exemplo:** Fluxo de recuperação de senha baseado apenas em perguntas secretas fáceis de adivinhar ou falta de limite de tentativas de compra/saque.
- **Prevenção:** Aplicar *Threat Modeling* (Modelagem de Ameaças) desde o planejamento e adotar padrões de design seguro.

## A05: Security Misconfiguration (Configuração Incorreta de Segurança)
Ocorre quando sistemas, servidores, frameworks ou serviços em nuvem são implantados com configurações padrão inseguras ou desnecessárias.
- **Exemplo:** Deixar modo *debug* ativo em produção, portas administrativas abertas, senhas padrão ou mensagens de erro detalhadas (*stack traces*) expostas ao usuário.
- **Prevenção:** Automatizar o *hardening* (endurecimento) de servidores, desativar recursos não utilizados e revisar permissões periodicamente.

## A06: Vulnerable and Outdated Components (Componentes Vulneráveis e Desatualizados)
Uso de bibliotecas, frameworks, pacotes ou sistemas operacionais com falhas públicas conhecidas (CVEs) e sem suporte.
- **Exemplo:** Manter uma versão antiga de um framework web ou biblioteca Python/Node com falha crítica documentada.
- **Prevenção:** Manter inventário de dependências atualizado, remover pacotes inúteis e monitorar boletins de segurança continuamente.

## A07: Identification and Authentication Failures (Falhas de Identificação e Autenticação)
Brechas na confirmação da identidade do usuário ou no gerenciamento de sessões, permitindo que atacantes assumam contas legítimas.
- **Exemplo:** Permitir senhas fracas, ausência de limite contra força bruta (*Rate Limiting*) ou tokens de sessão expostos na URL.
- **Prevenção:** Exigir Autenticação Multifator (MFA), impor políticas de senhas fortes, limitar tentativas de login e invalidar sessões após logout.

## A08: Software and Data Integrity Failures (Falhas de Integridade de Software e Dados)
Ocorre quando o código ou a infraestrutura confia em atualizações, plugins ou pipelines de CI/CD sem verificar sua origem ou integridade.
- **Exemplo:** Baixar dependências ou scripts de fontes não verificadas sem checagem de assinatura digital ou *hash*.
- **Prevenção:** Verificar assinaturas digitais e *hashes* (como `uv.lock` ou `package-lock.json`) e proteger pipelines de deploy.

## A09: Security Logging and Monitoring Failures (Falhas de Registro e Monitoramento)
Ausência de logs adequados ou falta de alertas para detectar, investigar e responder a atividades suspeitas em tempo hábil.
- **Exemplo:** Não registrar falhas repetidas de login ou alterações críticas de permissão, permitindo que um invasor aja por semanas sem ser notado.
- **Prevenção:** Registrar eventos críticos de autenticação e acesso com contexto suficiente, sem expor dados sensíveis nos logs, e configurar alertas.

## A10: Server-Side Request Forgery (SSRF)
Acontece quando uma aplicação busca um recurso remoto com base em uma URL fornecida pelo usuário sem validar o destino.
- **Exemplo:** Um campo de "importar imagem por URL" que permite ao atacante consultar serviços internos da rede (`http://localhost:8080/admin` ou metadados da nuvem).
- **Prevenção:** Validar e restringir URLs permitidas (*allowlist*), bloquear acesso a endereços de rede interna e segmentar a rede do servidor.

---

## Como o agente deve usar este guia
- Ao identificar uma falha em código ou infraestrutura, indique qual categoria do **OWASP Top 10** ela representa.
- Explique o risco em linguagem simples e conecte a prevenção às boas práticas defensivas.
