# Primeiro fluxo com LLM

Projeto de terminal que usa LangChain e o modelo Google Gemini `gemini-3.5-flash-lite` para resumir textos. As dependências e suas versões estão listadas em `tools/requirements.txt`.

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

## Arquivos principais

```text
.env_example
INSTALLGUILDE.md    # Instruções para instalar Python e pip
README.md
src/
tools/
  install.bat       # Instala as dependências no Windows
  install.sh        # Instala as dependências no macOS e Linux
  requirements.txt  # Dependências do projeto
  run.bat           # Executa o projeto no Windows
  run.sh            # Executa o projeto no macOS e Linux
USE.md              # Instruções de execução e uso
```
