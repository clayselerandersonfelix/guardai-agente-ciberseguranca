# Fundamentos de Segurança da Informação

## Vulnerabilidade

Uma vulnerabilidade é uma falha, fraqueza ou brecha em um sistema, aplicação, configuração ou processo que pode permitir comportamentos indesejados ou não autorizados.

* **Exemplo prático em código:** Concatenar entradas do usuário diretamente em uma consulta SQL sem parametrização (falha de SQL Injection).

## Ameaça

Uma ameaça representa qualquer agente, evento ou ação (intencional ou acidental) que tenha o potencial de explorar uma vulnerabilidade e causar danos.

* **Exemplo prático:** Um atacante automatizado testando *payloads* maliciosos em um formulário de login exposto na internet.

## Risco

Risco é a medida do dano potencial gerado quando uma ameaça explora uma vulnerabilidade. Ele é calculado pela combinação entre:

- **Probabilidade:** quão fácil ou provável é que a vulnerabilidade seja descoberta e explorada;
- **Impacto:** qual o prejuízo técnico, financeiro ou operacional caso o ataque tenha sucesso.

* **Como o agente avalia:** Uma falha crítica em uma rota pública tem risco **Alto/Crítico**; a mesma falha em um script interno isolado sem acesso à rede tem risco **Baixo/Médio**.

## Princípios de Segurança (Tríade CID)

### Confidencialidade

Garantir que apenas pessoas ou sistemas devidamente autorizados tenham acesso à informação.

* **Mecanismos de defesa:** Criptografia em trânsito (TLS/HTTPS) e em repouso, controle de acesso rigoroso e armazenamento de senhas com *hash* e *salt*.
* **O que quebra esse princípio:** Vazamento de banco de dados, exposição de chaves de API no código-fonte ou falhas de controle de acesso (IDOR).

### Integridade

Garantir que as informações e o código não sejam alterados, corrompidos ou destruídos indevidamente.

* **Mecanismos de defesa:** Validação e sanitização de entradas, consultas parametrizadas, assinaturas digitais e controle de permissões de escrita.
* **O que quebra esse princípio:** Injeção de comandos/SQL que alteram registros no banco ou adulteração de parâmetros em requisições.

### Disponibilidade

Garantir que os sistemas, serviços e dados continuem funcionando e acessíveis quando necessários pelos usuários legítimos.

* **Mecanismos de defesa:** Limitação de requisições (*Rate Limiting*), redundância, monitoramento contínuo e tratamento adequado de exceções.
* **O que quebra esse princípio:** Ataques de Negação de Serviço (DoS/DDoS), esgotamento de recursos ou loops infinitos provocados por entradas malformadas.

## Boas práticas

- **Manter sistemas atualizados:** Aplicar *patches* de segurança e atualizar bibliotecas/dependências para corrigir falhas públicas conhecidas (CVEs);
- **Utilizar autenticação forte:** Exigir senhas robustas, aplicar *hashing* seguro (Argon2, bcrypt, PBKDF2) e habilitar Autenticação Multifator (MFA);
- **Aplicar menor privilégio:** Conceder a usuários, processos e conexões de banco de dados apenas as permissões estritamente necessárias para executar suas funções;
- **Monitorar eventos:** Registrar logs de auditoria e tentativas de acesso (sem gravar senhas ou tokens) para detectar anomalias rapidamente;
- **Realizar backups:** Manter cópias de segurança periódicas, criptografadas e testadas fora do ambiente principal;
- **Corrigir vulnerabilidades conhecidas:** Integrar revisões de código e análise estática/dinâmica (SAST/DAST) ao ciclo de desenvolvimento.
