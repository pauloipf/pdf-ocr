# PDF OCR – Conversão de PDFs Escaneados em PDFs Pesquisáveis

Este projeto converte documentos PDF escaneados (não pesquisáveis) em PDFs pesquisáveis utilizando **OCR (Optical Character Recognition)** via **Tesseract OCR**. Ele mantém a aparência original do documento e adiciona uma camada de texto pesquisável, permitindo localizar e copiar conteúdo.

---

## 🚀 Funcionalidades
- Converte qualquer PDF escaneado em um PDF pesquisável.
- Utiliza Tesseract OCR, garantindo alta qualidade de reconhecimento.
- Mantém o layout visual original.
- Funciona com PDFs de várias páginas.
- Pode ser executado facilmente via terminal.

---

## 🧰 Tecnologias utilizadas
- **Python 3.10+**
- **pytesseract** (wrapper para Tesseract OCR)
- **pdf2image**
- **PyPDF2**
- **Pillow (PIL)**
- **Tesseract OCR** instalado no sistema

---

## 📦 Instalação

### 1. Criar e ativar ambiente virtual
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
# ou
venv\Scripts\activate    # Windows
```

### 2. Instalar dependências
```bash
pip install pytesseract pdf2image PyPDF2 Pillow
```

### 3. Instalar Tesseract no sistema
**macOS (Homebrew):**
```bash
brew install tesseract
```

**Ubuntu/Debian:**
```bash
sudo apt-get install tesseract-ocr
```

**Windows:**  
Instale via:  
https://github.com/UB-Mannheim/tesseract/wiki

---

## ▶️ Como usar

No terminal, execute:

```bash
python ocr_pdf.py input.pdf output_ocr.pdf
```

Exemplo:

```bash
python ocr_pdf.py documentos/scan.pdf scan_pesquisavel.pdf
```

---

## 🛠 Como funciona
1. O PDF original é convertido em imagens.
2. Cada página é submetida ao Tesseract, gerando um PDF OCR por página.
3. Todos os PDFs são mesclados em um único documento final pesquisável.
4. Arquivos temporários são removidos automaticamente.

---

## 📁 Estrutura do projeto
```
pdf-ocr/
│── ocr_pdf.py
│── README.md
│── .gitignore
│── venv/
```

---

## 🤝 Contribuições
Contribuições são bem-vindas!  
Sinta-se à vontade para abrir issues ou enviar pull requests.

---

## 📜 Licença
Este projeto é distribuído sob a licença MIT. Confira o arquivo LICENSE (se aplicável).

---

## ✨ Autor
**Paulo Peruzzo**  
Projeto criado para automatizar a conversão de PDFs escaneados em PDFs totalmente pesquisáveis com Python.

