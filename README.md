# Primeiro fluxo com LLM

Projeto de terminal que usa LangChain e o modelo Google Gemini `gemini-3.5-flash-lite` para resumir textos. As dependências e suas versões estão listadas em `tools/requirements.txt`.

## Problema, público e funcionamento

O projeto ajuda pessoas que precisam extrair rapidamente as ideias principais de textos extensos. O público previsto inclui estudantes e pessoas que leem ou revisam documentos longos.

Um LLM é usado porque resumir exige identificar contexto, relações entre ideias e informações relevantes, em vez de apenas cortar ou selecionar trechos por tamanho. O programa recebe o texto no terminal, envia uma instrução de resumo ao Gemini e exibe a resposta em tópicos.

O escopo atual é intencionalmente pequeno: uma conversa por vez, sem histórico, interface gráfica ou persistência de textos. A qualidade e a fidelidade do resumo dependem do modelo; revise informações importantes antes de utilizá-las.

## Evolução por nível

- **Básico (`v1.0.0`)**: agente acessível pelo terminal para receber texto e devolver um resumo.
- **Intermediário (`v2.0.0`)**: organização da entrega e execução do projeto, incluindo scripts de instalação e inicialização.
- **Correção (`v2.1.0`)**: ajuste do `run.bat` do nível intermediário; não representa, por si só, uma entrega Avançada.
- **Avançado**: ainda não comprovado no código versionado. Configurações de geração externas ao código, logs de execução sem conteúdo sensível e teste simulado do agente ainda precisam ser implementados. O arquivo atual fixa o modelo no código e os testes de credenciais chamam o serviço real.

Os tags `v1.0.0`, `v2.0.0` e `v2.1.0` estão no histórico Git local. Eles não demonstram três níveis concluídos: os dois últimos registram o Intermediário e sua correção.

## 1. Baixe o projeto

Escolha uma das opções abaixo. Nos próximos passos, execute os comandos a partir da pasta principal do projeto, que contém `README.md`, `src/` e `tools/`.



### Opção A: baixando o arquivo compactado

1. Abra a página do [repositório no GitHub](https://github.com/Matheus1-27/Primeiro-fluxo-com-llm).
2. Clique no botão verde escrito **Code** e depois em **Download ZIP**.
3. Quando o download terminar, extraia o arquivo ZIP para uma pasta de sua preferência.
4. Abra essa pasta extraída. Ela pode ter um nome como `Primeiro-fluxo-com-llm-main`; confirme que dentro dela estão `README.md`, `src/` e `tools/`.
5. Abra um terminal nessa pasta. No Windows, você pode abrir a pasta no Explorador de Arquivos, clicar na barra de endereço, digitar `powershell` e pressionar Enter. No macOS/Linux, abra o Terminal e use `cd` para entrar na pasta extraída.

Não é necessário instalar Git ao escolher esta opção.



### Opção B: usando Git

Esta opção requer que o Git esteja instalado. Se ainda não tiver, instale-o pelo [site oficial do Git](https://git-scm.com/downloads) e abra um novo terminal.

1. Abra o PowerShell no Windows ou o Terminal no macOS/Linux.
2. Confira se o Git está disponível:

   ```bash
   git --version
   ```

3. Navegue até o local onde deseja guardar o projeto. Os comandos abaixo usam a pasta `Documents`; se preferir outro local, ajuste o primeiro comando.

   ```powershell
   Set-Location "$HOME\Documents"
   git clone https://github.com/Matheus1-27/Primeiro-fluxo-com-llm.git
   Set-Location Primeiro-fluxo-com-llm
   ```

No macOS ou Linux:

```bash
cd ~/Documents
git clone https://github.com/Matheus1-27/Primeiro-fluxo-com-llm.git
cd Primeiro-fluxo-com-llm
```

## 2. Requisitos

- Python **3.12 ou superior**.
- `pip` do Python selecionado, necessário para instalar as dependências. Em algumas distribuições Linux, ele precisa ser instalado separadamente; consulte o [guia de instalação](INSTALLGUILDE.md).
- Uma chave de API do Google AI Studio.
- Acesso à internet para baixar dependências e consultar o modelo.
- Git somente se você escolheu clonar o projeto; ele não é necessário para baixar o ZIP.

Se ainda não instalou o Python e o pip, siga o [guia de instalação](INSTALLGUILDE.md). Confira se o Python e o pip estão disponíveis no terminal:

```powershell
py -3.12 --version
py -3.12 -m pip --version
```

No macOS ou Linux, use:

```bash
python3 --version
python3 -m pip --version
```

O primeiro comando deve mostrar Python 3.12 ou superior. O segundo deve mostrar a versão do `pip`. Se algum comando não funcionar, consulte a seção de solução de problemas do [guia de instalação](INSTALLGUILDE.md).

Se preferir não usar o terminal, siga a configuração visual pelo VS Code na seção 4; nela você selecionará o interpretador Python 3.12 ou superior.

## 3. Crie uma chave de API do Google

1. Acesse [Google AI Studio - API keys](https://aistudio.google.com/apikey) e entre na sua conta Google.
2. Se for solicitado, aceite os termos de uso.
3. Na página de chaves, clique em **Create API key**. Não é obrigatório selecionar um projeto existente; se o AI Studio pedir um nome, informe um nome para o projeto e continue.
4. Copie a chave gerada e mantenha-a privada. Não a envie a outras pessoas, não a publique e não a coloque diretamente no código.
5. Crie o arquivo `.env` na pasta principal do projeto. Você pode copiar o exemplo pelo terminal ou criar um arquivo novo pela interface do VS Code.

   Para fazer isso sem terminal no VS Code, se ainda não abriu o projeto, selecione **File > Open Folder...** e escolha a pasta principal. Depois, abra o painel **Explorer**, clique em **New File** na pasta principal e dê ao arquivo exatamente o nome `.env`.

   No Windows, pelo PowerShell:

   ```powershell
   Copy-Item .env_example .env
   ```

   No macOS ou Linux:

   ```bash
   cp .env_example .env
   ```

6. Abra o `.env` em um editor de texto, substitua o texto de exemplo pela chave copiada e salve o arquivo. Se criou o arquivo pelo VS Code, cole nele a linha abaixo:

   ```dotenv
   GOOGLE_API_KEY="COLE_A_CHAVE_COPIADA_AQUI"
   ```

   Substitua `COLE_A_CHAVE_COPIADA_AQUI` pelo valor real da sua chave; não mantenha esse texto de exemplo. O `.env` deve ficar na pasta principal do projeto, ao lado do `README.md`. Ele está listado no `.gitignore` para evitar que a chave seja enviada ao Git.

## 4. Instale as dependências

### Pelo VS Code, sem digitar comandos no terminal

1. Instale o [Visual Studio Code](https://code.visualstudio.com/), se ainda não o tiver.
2. Se a pasta do projeto ainda não estiver aberta, selecione **File > Open Folder...** e escolha a pasta principal, aquela que contém `README.md`, `src/` e `tools/`.
3. Abra **Extensions** pelo ícone de quadradinhos na barra lateral. Procure e instale as extensões da Microsoft [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python) e [Python Environments](https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-python-envs).
4. Abra a Command Palette com `Ctrl+Shift+P` no Windows/Linux ou `Cmd+Shift+P` no macOS. Pesquise e selecione **Python: Create Environment**.
5. Selecione **Venv**, escolha um interpretador Python **3.12 ou superior** e, quando o VS Code perguntar quais dependências instalar, selecione `tools/requirements.txt`.
6. Aguarde a criação do ambiente e a instalação dos pacotes. O VS Code selecionará esse ambiente para o projeto. Ele ficará isolado na pasta `.venv` e não afetará outros projetos.

Não é necessário digitar comandos no terminal para criar o ambiente ou instalar as dependências. Se o VS Code não encontrar um interpretador Python, instale o Python seguindo o [guia de instalação](INSTALLGUILDE.md) e tente novamente.

### Pelo terminal

Se preferir, execute o comando correspondente no terminal aberto na pasta principal do projeto.

No Windows:

```powershell
py -3.12 -m pip install -r tools/requirements.txt
```

No macOS ou Linux:

```bash
python3 -m pip install -r tools/requirements.txt
```

Esses comandos instalam as dependências e versões listadas em `tools/requirements.txt` globalmente no Python selecionado e podem afetar outros projetos. Algumas distribuições Linux e instalações do Python gerenciadas pelo sistema operacional bloqueiam instalações globais pelo `pip`; não force a instalação ignorando essa proteção. Nesses casos, prefira o ambiente virtual criado pelo VS Code ou use uma instalação do Python 3.12 ou superior que permita instalar pacotes globalmente.

## 5. Execute o projeto

Para iniciar pelo VS Code, abra `src/main.py` e clique no botão **Run Python File** (ícone de reprodução) no canto superior direito do editor. O VS Code abrirá o terminal integrado automaticamente: o projeto é um programa de terminal e é nele que você digita o texto a resumir e, ao terminar, `sair`. Não é preciso digitar comandos para iniciar o programa.

Para outras formas de execução e mais detalhes de uso, consulte [USE.md](USE.md).

## Configuração atual do LLM

O acesso ao Gemini usa `GOOGLE_API_KEY` no `.env`, conforme as instruções acima. O projeto não registra essa chave no Git. O arquivo de exemplo existente chama-se `.env_example`.

No código atual, o nome do modelo (`gemini-3.5-flash-lite`) e os parâmetros de geração não são configuráveis pelo `.env`; é necessário alterar o código para mudá-los. A configuração avançada por arquivo de ambiente ainda é uma limitação, não um recurso entregue.

## Exemplo de entrada e saída

Entrada ilustrativa:

```text
A biblioteca municipal ampliará o horário a partir de segunda-feira.
Durante a semana, ficará aberta até as 20h. Aos sábados, funcionará
das 9h às 13h. A mudança será avaliada após três meses.
```

Saída ilustrativa (o texto real varia conforme a resposta do modelo):

```text
- A biblioteca ampliará o horário a partir de segunda-feira.
- Durante a semana, ficará aberta até as 20h; aos sábados, das 9h às 13h.
- A mudança será avaliada após três meses.
```

## Testes

O teste `test_mensagemUsuario` verifica localmente o reconhecimento de entrada vazia, numérica e alfanumérica. Ele não chama o LLM. Uma verificação isolada dos métodos de validação passou no Python 3.13.0; isso não substitui a execução da suíte com pytest.

Os testes estão escritos no formato pytest, mas `pytest` não está listado em `tools/requirements.txt`. Para executar apenas o teste local, instale o pytest e configure o caminho de importação:

Windows PowerShell:

```powershell
python -m pip install pytest
$env:PYTHONPATH = "$PWD\src"
python -m pytest test\exceptions_test.py -k test_mensagemUsuario -v
```

macOS/Linux:

```bash
python3 -m pip install pytest
PYTHONPATH=src python3 -m pytest test/exceptions_test.py -k test_mensagemUsuario -v
```

**Teste real, não simulado:** `test_credenciais` chama `meuAgente("teste")` para validar a credencial. Isso faz uma solicitação real ao Gemini e exige chave válida, rede e cota disponível. Não foi executado nesta validação documental. Não há atualmente teste do agente com resposta ou erro simulados.

## Logs e privacidade

O programa atual apresenta mensagens no terminal, mas não possui logging estruturado nem grava um histórico de execução. O texto fornecido é enviado ao serviço Gemini; não inclua dados pessoais ou conteúdo confidencial. A validação de credenciais também envia a palavra fixa `teste` ao modelo no início da execução.

## Versões e limitações conhecidas

- Versão declarada para execução: Python 3.12 ou superior. A inspeção local foi feita com Python 3.13.0; uma instalação limpa não foi validada.
- Bibliotecas principais conforme `tools/requirements.txt`: `langchain==1.5.1`, `langchain-google-genai==4.5.0`, `google-genai==3.5.0` e `python-dotenv==1.2.4`.
- Requer acesso à internet, chave válida e disponibilidade/cota da API Google.
- O modelo é fixo no código, e não há parâmetros de geração configuráveis externamente.
- Uma mensagem composta somente por espaços não é considerada vazia pela validação atual.
- O teste de credenciais depende de uma chamada real ao Gemini; não há teste simulado para esse fluxo.
- Não há tratamento geral de falhas de configuração do serviço, persistência de respostas ou validação factual dos resumos.
- O arquivo de exemplo é `.env_example` (não `.env.example`) e pytest não está incluído no arquivo de dependências.

## Vídeo

Link ainda não disponível.

O [relatório de execução](RELATORIO_EXECUCAO.md) registra decisões, resultados verificados, limitações e itens pendentes de histórico e publicação.

## Arquivos principais

```text
.env_example
INSTALLGUILDE.md    # Instruções para instalar Python e pip
README.md
RELATORIO_EXECUCAO.md
src/
tools/
  install.bat       # Instala as dependências no Windows
  install.sh        # Instala as dependências no macOS e Linux
  requirements.txt  # Dependências do projeto
  run.bat           # Executa o projeto no Windows
  run.sh            # Executa o projeto no macOS e Linux
USE.md              # Instruções de execução e uso
```
