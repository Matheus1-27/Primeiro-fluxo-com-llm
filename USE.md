# Como usar o projeto

Este projeto oferece uma interface de terminal para resumir textos usando o modelo Google Gemini `gemini-3.5-flash-lite`. Antes de executar, conclua a configuração descrita no [README.md](README.md): crie o arquivo `.env` com a chave de API e instale globalmente as dependências.

## Iniciar o programa

Após configurar o `.env` e instalar as dependências, você pode iniciar o programa pelo terminal no Windows, macOS ou Linux, ou pelo Explorador de Arquivos do Windows.

### Pelo terminal

No Windows, abra o PowerShell na pasta raiz do projeto e execute:

```powershell
Set-Location .\tools\
```

logo após execute:
``` powersheels
.\run.bat

```


No macOS ou Linux, abra o Terminal na pasta raiz do projeto e execute:

```bash
sh ./tools/run.sh
```

O script de execução inicia `src/main.py`; ele não instala as dependências. No Windows, execute `run.bat` estando na pasta `tools`, pois o caminho do módulo no script é relativo a essa pasta.

### Pelo gerenciador de arquivos do Windows

1. Abra a pasta principal do projeto no Explorador de Arquivos. Ela contém `README.md` e as pastas `src` e `tools`.
2. Abra a pasta `tools`.
3. Dê um duplo clique em `run.bat` para iniciar o programa em uma janela do terminal.
4. Interaja com o programa nessa janela; digite `sair` para encerrá-lo.

Essa forma de execução exige que o Python e as dependências estejam instalados e que o arquivo `.env` com a chave da API esteja na pasta principal do projeto.

## Interagir com o agente

1. Quando o programa solicitar uma mensagem, cole ou digite o texto que deseja resumir e pressione Enter.
2. O agente foi configurado para resumir textos em tópicos, destacando as informações importantes.
3. Digite `sair` e pressione Enter para encerrar.

Mensagens vazias ou compostas apenas por números são recusadas. O uso do agente requer conexão com a internet e uma chave de API válida no `.env`.

## Limite de tokens do Gemini

De acordo com a [documentação oficial do Gemini 3.5 Flash-Lite](https://ai.google.dev/gemini-api/docs/models/gemini-3.5-flash-lite), o modelo aceita até **1.048.576 tokens de entrada** e pode gerar até **65.536 tokens de saída** por solicitação.

Um token é uma unidade de texto processada pelo modelo: pode corresponder a uma palavra, parte de uma palavra ou pontuação. Como referência aproximada, 100 tokens equivalem a cerca de 60 a 80 palavras em inglês; em português, a quantidade varia. Portanto, tokens não são exatamente iguais a palavras ou caracteres.

Para você, isso significa que o modelo consegue receber textos muito longos e produzir uma resposta extensa. O limite de entrada inclui todo o conteúdo enviado ao modelo, não apenas o texto que você digitou. O limite de saída se aplica à resposta gerada. Esses valores são máximos técnicos, não uma garantia de que qualquer solicitação será processada: disponibilidade, cotas e condições da API do Google também podem se aplicar. Para textos grandes, considere enviá-los em partes se a solicitação falhar ou se preferir resumos por seção.

## Solução de problemas

- **Chave vazia ou inválida:** confira se `.env` está na raiz do projeto e se `GOOGLE_API_KEY` contém a chave correta, entre aspas ou sem elas.
- **Dependências ausentes:** execute novamente o instalador do seu sistema, conforme o [README.md](README.md).
- **Python não encontrado:** confirme que o Python 3.12 ou superior está instalado e disponível no terminal.
- **Instalação global bloqueada:** algumas instalações Linux/macOS protegem os pacotes do Python do sistema. Use uma instalação do Python 3.12 ou superior que permita instalar pacotes globalmente; não ignore a proteção do sistema operacional.