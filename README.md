LangTransly — Language Translation Tool
LangTransly is a simple and accessible language translation application built with Python and Streamlit. It allows users to translate text between multiple languages using the MyMemory Translation API.

Features
Translate text between 27 languages
Select source and target languages
Swap languages with one click
View translated text instantly
Copy translation results
View recent translation history
Simple and responsive user interface
Input validation and error handling
Tech Stack
Python
Streamlit
Requests
MyMemory Translation REST API
Project Structure
CodeAlpha_Language_Translation_Tool/
├── app.py
├── translator.py
├── requirements.txt
├── .gitignore
└── README.md
Installation and Setup
Clone the repository:
git clone https://github.com/rabeesa-khan/CodeAlpha_LanguageTranslator.git
Open the project directory:
cd CodeAlpha_LanguageTranslator
Create and activate a virtual environment (optional):
python -m venv .venv
Windows PowerShell:

.venv\Scripts\Activate.ps1
Install dependencies:
pip install -r requirements.txt
Run the application:
streamlit run app.py
Translation API
LangTransly uses the MyMemory Translation REST API to process translation requests. The application sends the input text and selected language pair to the API and displays the returned translation.

An internet connection is required.

Run Online
The application can be deployed using Streamlit Community Cloud by connecting this GitHub repository and selecting app.py as the entry point.

Author
Rabeesa Khan

GitHub: @rabeesa-khan

Built as part of the CodeAlpha AI Internship — Language Translation Tool Task.