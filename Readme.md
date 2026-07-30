# 🌐 Language Translator Assistant using Google Gemini API

A simple Python application that translates text from one language to another using the **Google Gemini API** (`gemini-2.5-flash` model).

---

## 📌 Project Overview

This project demonstrates how to build a Language Translator Assistant using the Google Gemini API. It reads the Gemini API key from a `.env` file, initializes the Gemini client, sends a translation prompt to the model, and prints only the translated text.

---

## 🚀 Features

- Translate text between different languages
- Uses **Google Gemini 2.5 Flash** model
- Secure API key management with `.env`
- Simple and beginner-friendly Python implementation
- Prints only the translated output

---

## 📁 Project Structure

```
Language-Translator-Assistant/
│
├── app.py              # Main application
├── .env                # Stores Gemini API key
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

---

## ⚙️ Prerequisites

- Python 3.10 or later
- Google Gemini API Key

---

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/language-translator-assistant.git
```

```bash
cd language-translator-assistant
```

### 2. Create a Virtual Environment (Optional)

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure API Key

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your actual Google Gemini API key.

---

## 📚 Required Libraries

Install manually if needed:

```bash
pip install google-genai python-dotenv
```

---

## ▶️ How It Works

1. Load the `.env` file.
2. Read the Gemini API key using:

```python
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
```

3. Initialize the Gemini client.
4. Accept a translation prompt.
5. Send the prompt to the **gemini-2.5-flash** model.
6. Return only `response.text`.
7. Print the translated text.

---

## 🧠 Functionality

The application includes a function:

```python
language_translator(user_prompt)
```

### Parameters

| Parameter | Type | Description |
|-----------|------|-------------|
| user_prompt | string | Translation prompt provided by the user |

### Returns

- Translated text (`response.text`)

---

## 💻 Example Prompt

```text
Translate the following sentence into Telugu:

"Good Morning! Have a nice day."
```

### Example Output

```text
శుభోదయం! మీ రోజు ఆనందంగా గడవాలి.
```

---

## ▶️ Run the Application

```bash
python app.py
```

---

## 📖 Expected Output

The terminal should display **only** the translated text.

Example:

```text
Hola, ¿cómo estás?
```

---

## 🛠 Technologies Used

- Python
- Google Gemini API
- google-genai
- python-dotenv

---

## 📋 Requirements

```text
google-genai
python-dotenv
```

---

## 📌 Important Notes

- Store the API key only in the `.env` file.
- Never hardcode the API key in your source code.
- Use `os.getenv("GEMINI_API_KEY")` to load the key.
- Use the `google.genai` module for Gemini API interactions.
- Return only `response.text` from the translation function.
- Print only the translated output without any additional labels.

---

## 🎯 Learning Outcomes

After completing this project, you will understand how to:

- Load environment variables securely
- Configure the Google Gemini API
- Use the `google.genai` Python SDK
- Generate AI-powered translations
- Build a simple AI assistant using Python

---

## 👨‍💻 Author

**Venkateswarlu Kandukuri**

B.Tech Computer Science and Engineering

Aspiring AI & Full Stack Developer

---

## 📄 License

This project is for educational and learning purposes.
