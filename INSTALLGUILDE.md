# Instalação do Python e do pip

Este guia explica como instalar o Python e verificar se o `pip` está disponível. O projeto precisa do **Python 3.12 ou superior**. Siga apenas a seção do seu sistema operacional.

> O `pip` é o instalador de pacotes do Python. Nas instalações oficiais descritas abaixo, ele normalmente é instalado junto com o Python.

## Windows 10 ou 11

### 1. Baixe o instalador

1. Acesse [python.org/downloads/windows](https://www.python.org/downloads/windows/).
2. Baixe uma versão do Python **3.12 ou superior**. Para a maioria dos computadores, escolha o instalador **Windows installer (64-bit)**.
3. Abra o arquivo baixado.

### 2. Instale o Python

1. Na primeira tela do instalador, marque **Add python.exe to PATH**.
2. Clique em **Install Now** e aguarde a conclusão.
3. Se o Windows perguntar se deseja permitir alterações, confirme para continuar.
4. Feche e abra novamente o PowerShell ou o Prompt de Comando para que ele reconheça a instalação caso esteja aberto.

### 3. Confira o Python e o pip

Abra o PowerShell ou o Prompt de Comando e execute:

```powershell
py --version
py -m pip --version
```

O primeiro comando deve mostrar Python 3.12 ou superior. O segundo deve mostrar a versão do `pip` e o caminho onde ele foi instalado.

Se o `pip` não estiver disponível, instale-o com:

```powershell
py -m ensurepip --upgrade
```

Depois, repita `py -m pip --version` para confirmar.

## macOS

### 1. Baixe o instalador

1. Acesse [python.org/downloads/macos](https://www.python.org/downloads/macos/).
2. Baixe uma versão do Python **3.12 ou superior** compatível com seu Mac.
3. Abra o arquivo `.pkg` baixado e siga as etapas do instalador até a conclusão.

### 2. Confira o Python e o pip

1. Abra o aplicativo **Terminal**. Você pode encontrá-lo pelo Spotlight.
2. Execute:

```bash
python3 --version
python3 -m pip --version
```

O primeiro comando deve mostrar Python 3.12 ou superior. O segundo deve mostrar a versão do `pip` e o caminho onde ele foi instalado.

Se o `pip` não estiver disponível, tente instalá-lo com:

```bash
python3 -m ensurepip --upgrade
```

Depois, repita `python3 -m pip --version` para confirmar.

## Linux

Os comandos variam conforme a distribuição. Use os comandos correspondentes à sua distribuição em uma janela do Terminal.

### Ubuntu ou Debian

1. Atualize a lista de pacotes:

```bash
sudo apt update
```

2. Instale Python e pip:

```bash
sudo apt install python3 python3-pip
```

3. Confira as versões:

```bash
python3 --version
python3 -m pip --version
```

O Python instalado precisa ser **3.12 ou superior** para este projeto. Se a versão exibida for mais antiga, consulte a documentação da sua distribuição para instalar uma versão mais recente antes de continuar.

### Fedora

1. Instale Python e pip:

```bash
sudo dnf install python3 python3-pip
```

2. Confira as versões:

```bash
python3 --version
python3 -m pip --version
```

O Python instalado precisa ser **3.12 ou superior**. Se a versão exibida for mais antiga, consulte a documentação da sua distribuição para instalar uma versão mais recente.

## Problemas comuns

- **O comando não é reconhecido:** feche e reabra o terminal. No Windows, se continuar acontecendo, execute novamente o instalador e habilite **Add python.exe to PATH**.
- **A versão do Python é anterior à 3.12:** instale uma versão mais recente e confira novamente com o comando da sua plataforma.
- **O comando `pip` não funciona:** use `py -m pip` no Windows ou `python3 -m pip` no macOS e Linux. Essa forma também garante que o `pip` será executado pelo Python correto.
- **O terminal pede uma senha no Linux:** ao usar `sudo`, digite a senha da sua conta. Os caracteres digitados não aparecem na tela; pressione Enter ao terminar.

Quando o Python e o pip estiverem instalados, siga as instruções de configuração do projeto no [README.md](README.md).