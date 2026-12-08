# Relatório de execução

## Evolução

| Nível | Entrega registrada |
|---|---|
| Básico | `v1.0.0`: agente de resumo interativo pelo terminal. |
| Intermediário | `v2.0.0`: organização da execução e scripts de suporte. |
| Correção do Intermediário | `v2.1.0`: ajuste de `run.bat`; não é um nível Avançado. |
| Avançado | Pendente: configuração externa dos parâmetros do LLM, logs sem conteúdo sensível, teste simulado e validação em ambiente limpo não estão presentes/comprovados no repositório atual. |

## Decisões principais

| Decisão | Alternativa considerada | Justificativa |
|---|---|---|
| Usar Google Gemini com integração LangChain | Chamar a API diretamente | A integração já está no código e abstrai a chamada ao provedor. |
| Manter interação pelo terminal | Criar interface gráfica ou serviço web | O fluxo atual é pequeno e permite testar a entrada e saída sem infraestrutura adicional. |
| Ler a chave de API pelo `.env` | Fixar a chave no código | Evita incluir credenciais no código versionado. |

## Testes e resultados

| Teste | Entrada ou situação | Resultado esperado | Resultado obtido |
|---|---|---|---|
| Validação local de entrada (verificação isolada, sem LLM) | Texto vazio, somente números e texto alfanumérico | Método reconhece vazio e números, sem classificar texto alfanumérico como numeral | Aprovado no Python 3.13.0; nenhuma solicitação ao Gemini foi feita. |
| Entrada composta somente por espaços | `"   "` | Recusar como entrada vazia | Falha: `eVazio()` retorna `False`, então a aplicação aceita a entrada. Identificado na mesma verificação local; permanece sem correção porque esta alteração foi limitada à documentação. |
| Testes pelo pytest | Tentativa de executar `test_mensagemUsuario` no ambiente local | Rodar os testes automatizados locais | Não executado pelo runner: `pytest` não está instalado no ambiente e não consta em `tools/requirements.txt`. O README documenta a instalação avulsa e o comando seletivo. |
| Validação da credencial | `test_credenciais` chama `meuAgente("teste")` | Confirmar acesso válido ao Gemini | Não executado: é uma chamada real, depende de credencial/rede/cota e não é um teste simulado. |
| Validação em ambiente limpo | Instalar dependências e seguir o README em novo ambiente | Reproduzir instalação, testes e execução | Não realizada. |

## Falhas e limitações

- O runner pytest ausente foi identificado ao tentar executar o teste local; a dependência também não consta no arquivo de dependências. O README registra a instalação separada necessária. A limitação permanece porque esta tarefa foi restrita à documentação.
- A verificação atual de credenciais realiza uma solicitação real ao Gemini na inicialização. Não foi executada durante esta validação para evitar uma chamada externa não necessária.
- Os parâmetros do Gemini são fixos em `src/agente.py`; não há configuração externa de modelo ou geração.
- O programa não tem logging estruturado e não há resposta/erro simulado nos testes.
- A configuração foi inspecionada em Python 3.13.0, mas não foi instalada nem validada em ambiente limpo.
- Não há link de vídeo fornecido.
- O checkout local possui as branches `main` e `development`, ambas no mesmo commit local; não foi encontrado PR que comprove integração de branch. O remoto `main` ainda aponta para `v2.0.0`. Não se afirma que houve merge por PR.
- Os tags existentes cobrem o Básico (`v1.0.0`) e o Intermediário (`v2.0.0`); `v2.1.0` corrige o Intermediário. Um tag de Avançado ainda não está comprovado.

## Uso de IA no desenvolvimento

| Ferramenta | Tarefa | Resultado aproveitado | Correções e verificação |
|---|---|---|---|
| Assistente de IA no VS Code | Revisar o conteúdo existente e redigir complementos documentais com base no código, dependências e histórico Git. | Seções de visão geral, instalação/testes, limitações e este relatório. | Os resultados foram conferidos contra os arquivos versionados e uma verificação local de entrada sem chamada ao LLM. Nenhum código foi alterado nesta etapa. |
