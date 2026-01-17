# Compressor PDF (ultra-leve)

Uma pequena aplicação desktop em Python para reduzir o tamanho de arquivos PDF por rasterização de páginas (conversão em imagens JPEG embutidas). Interface gráfica simples construída com CustomTkinter; processamento de PDF feito com PyMuPDF (fitz).

## Recursos

- Interface gráfica minimalista com slider de intensidade.
- Compressão por rasterização de páginas (controle de DPI e qualidade JPEG).
- Geração de um novo PDF com sufixo `_comprimido` no mesmo diretório do original.
- Empacotável como executável (PyInstaller) — veja observações sobre licença abaixo.

## Requisitos

- Windows (testado), Python 3.8+ (o repositório usa venv com Python 3.13).
- Dependências Python:
  - customtkinter (ex.: 5.2.2)
  - PyMuPDF (ex.: 1.26.7)

Instale as dependências em um ambiente virtual:

```powershell
# criar e ativar venv (se ainda não tiver)
python -m venv venv
.\venv\Scripts\Activate.ps1

# instalar dependências
pip install customtkinter PyMuPDF
```

> Observação: `tkinter` geralmente já vem com as instalações padrão do Python no Windows.

## Uso

1. Ative seu ambiente virtual (se aplicável):

```powershell
.\venv\Scripts\Activate.ps1
```

2. Execute a aplicação:

```powershell
python compressor.py
```

3. Na janela que abrir:
   - Clique em "Buscar PDF" e selecione o arquivo.
   - Ajuste o slider de intensidade (mais alto = mais compressão, menos qualidade).
   - Clique em "Reduzir Agora".
   - O arquivo comprimido será salvo no mesmo diretório com o sufixo `_comprimido.pdf`.

## Como empacotar em EXE (PyInstaller)

Exemplo básico de comando para gerar um executável (Windows):

```powershell
pip install pyinstaller
pyinstaller --noconsole --onefile --collect-all customtkinter --add-data "icon.ico;." --icon="icon.ico" --name "Compressor_PDF" compressor.py
```

Atenção: se empacotar o executável incluindo as dependências (especialmente `PyMuPDF`), o resultado estará sujeito à licença da(s) biblioteca(s) usadas — leia a seção de Licença abaixo antes de distribuir.

## Licença

O projeto contém dependências com licenças que afetam a forma de distribuição:

- O código deste repositório está licenciado sob a GNU Affero General Public License v3 (AGPL-3.0-or-later). Consulte o arquivo `LICENSE` para o texto completo.

- Dependência importante: `PyMuPDF` é distribuído sob dupla licença — AGPL-3.0 (padrão) ou licença comercial da Artifex. Isso significa que, se você distribuir um executável que inclua `PyMuPDF`, você deve cumprir os termos da AGPL (por exemplo, distribuir o código-fonte sob AGPL e incluir os avisos de licença), salvo se tiver obtido uma licença comercial.

Se você preferir licenciar este projeto de forma mais permissiva (por exemplo MIT ou domínio público), será necessário remover ou substituir `PyMuPDF` por uma alternativa com licença compatível e garantir que nenhuma versão AGPL seja empacotada com o binário.

## Dicas e solução de problemas

- Se o botão "Reduzir Agora" permanecer desabilitado, verifique se selecionou um arquivo PDF válido.
- Erros relacionados a bibliotecas ausentes: certifique-se de que o `venv` está ativado e que `pip install` completou com sucesso.
- `PyMuPDF` às vezes gera erros em PDFs muito complexos — se ocorrerem falhas, verifique o traceback no console para ter pistas.

## Créditos

- PyMuPDF (fitz) — manipulação de PDF e rasterização.
- CustomTkinter — componentes modernos para a interface Tkinter.
- Gemini para gerar esse READ.me pois sou preguiçoso e para as imagens.

## Contribuições

Contribuições são bem-vindas. Considere abrir uma issue antes de enviar PRs que mudem dependências críticas (por exemplo, trocar PyMuPDF por outra biblioteca) — isso tem implicações de licença e qualidade.


## Atenção!
- Usar os dois níveis mais altos de compactação pode deixar seu PDF ilegível.
- Usar o nível mais baixo de compactação pode deixar seu PDF maior e ainda assim não aumenta a qualidade dele... vai entender...
