# RAG (Retrieval-Augmented Generation)

> Author: **Suresh Nenavath**

A simple Retrieval-Augmented Generation (RAG) pipeline using LangChain, OpenRouter, and local vector search.

---

## 🚀 Getting Started

### 1. Clone the Repository

```
git clone https://github.com/sureshnenavath/RAG.git
cd RAG
```

Or add as a remote:
```
git remote add origin https://github.com/sureshnenavath/RAG.git
```

### 2. Create and Activate a Virtual Environment

**Windows:**
```
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Create a `.env` file in the project root with your API keys:

```
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

- Get your OpenRouter API key from [https://openrouter.ai/](https://openrouter.ai/)

### 5. Prepare Your Data

- Place your PDF, TXT, or other supported files in the `data/` directory.

### 6. Run the Application

```
python app.py
```

You will be prompted to enter your query in the terminal. Answers will be displayed with rich Markdown formatting.

---

## 📂 Project Structure

```
RAG/
├── app.py
├── requirements.txt
├── .env
├── README.md
├── data/
├── src/
│   ├── data_loader.py
│   ├── embedding.py
│   ├── search.py
│   ├── vectorstore.py
│   └── __init__.py
└── ...
```

---

## 🤝 Author

**Suresh Nenavath**

---

## 📄 License

This project is for educational and research purposes.
