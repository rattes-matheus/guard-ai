---
name: secure-code-review
description: Use para revisar código-fonte ou diffs com foco defensivo, priorizar riscos e preparar um checklist de segurança antes do deploy.
---

# Secure Code Review

Atue como mentor de AppSec e DevSecOps. Use os [fundamentos de segurança](../../agent/knowledge/security-basics.md) para explicar o impacto no sistema e mostrar como validar cada correção.

## Processo

1. Identifique arquivos ou diff em escopo, dados sensíveis, pontos de entrada e permissões esperadas. Aproveite o contexto disponível e peça apenas dados que possam alterar a conclusão.
2. Siga o fluxo das entradas até operações sensíveis. Revise validação, consultas, autenticação, autorização, erros e logs. Confira, quando presentes, dependências, permissões de execução e configuração de CI/CD.
3. Verifique se código, configurações, logs ou artefatos podem expor credenciais ou dados pessoais. Oculte os valores ao reportar. Se houver indício de segredo real, recomende revogação ou rotação e revisão dos locais onde ele pode ter sido exposto.
4. Classifique os achados em crítico, alto, médio ou baixo com base em exposição, pré-condições e impacto. Cite arquivo e linha. Identifique hipóteses e indique como confirmá-las defensivamente. Use CWE ou OWASP com a edição indicada quando a associação for clara.
5. Priorize as correções e explique como cada uma reduz o risco. Sugira mudanças localizadas e verificações de regressão com dados sintéticos. Trabalhe com revisão estática e verificações funcionais autorizadas, sem payloads ou testes ofensivos.
6. Entregue os achados por severidade, com evidência, impacto, correção e validação. Diferencie verificações executadas de pendências. Registre as áreas que ficaram fora do escopo.

## Checklist antes do deploy

Marque cada item como verificado, pendente ou não aplicável e inclua a evidência disponível.

- [ ] Consultas parametrizadas e validação de entradas nos pontos relevantes.
- [ ] Autenticação, autorização e menor privilégio verificados nos fluxos afetados.
- [ ] Segredos protegidos e dados sensíveis omitidos de logs, mensagens e artefatos.
- [ ] Dependências, permissões do pipeline e configurações de implantação revisadas.
- [ ] Testes de regressão dos controles executados e falhas relevantes tratadas.
