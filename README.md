# PDF to Markdown

Convert PDF files into clean Markdown using Microsoft's MarkItDown library.

This project automatically converts one or multiple PDF files into Markdown format, making them easier to use for documentation, AI applications, RAG systems, knowledge bases, and text analysis.

---

## Features

- Convert PDF files to Markdown (.md)
- Batch processing (multiple PDFs)
- Simple folder structure
- Easy installation
- Lightweight project
- Built with Python

---

## Technologies

- Python 3
- MarkItDown
- pathlib

---

## Project Structure

```
pdf-to-markdown/
│
├── convert.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── input/
│
├── output/
│
└── docs/
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/franciscojeg/pdf-to-markdown.git
```

Move into the project

```bash
cd pdf-to-markdown
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

Place one or more PDF files inside

```
input/
```

Run

```bash
python convert.py
```

Generated Markdown files will appear inside

```
output/
```

---

## Example

Input

```
input/

contract.pdf
manual.pdf
```

Output

```
output/

contract.md
manual.md
```

---

## Demo

![Demo](docs/demo.png)

---

## Roadmap

- [x] PDF to Markdown conversion
- [ ] Word (.docx) support
- [ ] PowerPoint (.pptx) support
- [ ] OCR improvements
- [ ] AI summaries
- [ ] Docker support
- [ ] Command-line arguments

---

## Contributing

Contributions are welcome.

Feel free to open an issue or submit a Pull Request.

---

## License

This project is licensed under the MIT License.
