
# LangTransly — Language Translation Tool

LangTransly is a simple and accessible language translation application built with Python and Streamlit. It allows users to translate text between multiple languages using the MyMemory Translation API.

## Features

- Translate text between 27 languages
- Select source and target languages
- Swap languages with one click
- View translated text instantly
- Copy translation results
- View recent translation history
- Simple and responsive user interface
- Input validation and error handling

## Tech Stack

- Python
- Streamlit
- Requests
- MyMemory Translation REST API

## Project Structure

```text
CodeAlpha_LanguageTranslator/
├── app.py
├── translator.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/rabeesa-khan/CodeAlpha_LanguageTranslator.git
```

2. Open the project directory:

```bash
cd CodeAlpha_LanguageTranslator
```

3. Create a virtual environment (optional):

```bash
python -m venv .venv
```

4. Activate it in Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
streamlit run app.py
```

## Translation API

LangTransly uses the MyMemory Translation REST API to process translation requests. The application sends the input text and selected language pair to the API and displays the returned translation.

An internet connection is required.

## Run Online

The application can be deployed using Streamlit Community Cloud by connecting this GitHub repository and selecting `app.py` as the entry point.

## Author

**Rabeesa Khan**

GitHub: [@rabeesa-khan](https://github.com/rabeesa-khan)
Live Demo: [LangTransly](https://codealpha-langtransly.streamlit.app/)
---

Built as part of the **CodeAlpha AI Internship — Language Translation Tool Task**.
