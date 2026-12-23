# AI Generated Text Cleaner

## Project Description
AI Generated Text Cleaner is a Python desktop application designed to remove unwanted characters and formatting commonly found in AI-generated text.

The application helps users produce cleaner, more readable text by removing emojis, unnecessary special symbols, Markdown formatting, and unusual Unicode characters while preserving meaningful content.

## Features
- Removes unwanted emojis and symbols.
- Removes Markdown headings, bold and italic formatting.
- Removes unnecessary underscores and backticks.
- Cleans repeated punctuation.
- Preserves useful punctuation and mathematical operators.
- Removes Markdown hyperlinks while keeping their text.
- Provides a simple desktop interface.
- Allows users to copy cleaned text.
- Includes a clear button to reset the text areas.

## Technologies Used
- Python 3.12
- Tkinter
- Regular Expressions (re)
- Unicode (unicodedata)

## Project Structure
```text
AI_Text_Cleaner/
│
├── main.py
├── text_cleaner.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

1. Clone this repository:

   `git clone YOUR_REPOSITORY_URL`

2. Navigate into the project folder:

   `cd AI_Text_Cleaner`

3. Create a virtual environment:

   `python -m venv .venv`

4. Activate the virtual environment:

   Windows PowerShell:
   `.venv\Scripts\Activate.ps1`

5. Run the application:

   `python main.py`

## How to Use
1. Launch the application.
2. Paste or type AI-generated text into the input area.
3. Click **Clean Text**.
4. View the cleaned result.
5. Click **Copy Cleaned Text** to copy the output.
6. Use **Clear** to reset the application.

## Author
CSC331 AI Project

## License
This project is intended for educational purposes.