# 🤖 AI Information Extractor

An AI-powered application that extracts meaningful information from unstructured text and converts it into structured JSON.

Built using Python, Ollama, Llama 3.2, Pydantic and Streamlit.

## 📌 About This Project

This project is part of my daily AI Engineer learning journey.

Today, I learned how System Prompts and Structured Outputs work in Large Language Models (LLMs).

Instead of just learning the theory, I wanted to implement these concepts in a practical application.

So, I built an AI Information Extractor that takes unstructured text, understands the content using an LLM, extracts important information and returns it in a predefined JSON structure.

## 🎯 Features

- Extract names, email addresses and phone numbers.
- Identify education and technical skills.
- Extract experience and location.
- Generate AI-powered summaries.
- Convert unstructured text into structured JSON.
- Validate AI responses using Pydantic.
- Download extracted information as a JSON file.
- Run AI models locally using Ollama without requiring paid API keys.

## 🧠 What I Learned Today

As part of my AI Engineer learning journey, I studied and implemented the following concepts:

| Concept | What I Learned |
|---|---|
| System Prompts | How to define AI behaviour and instructions |
| User Prompts | How users provide input to an AI model |
| Prompt Engineering | How to design effective prompts |
| Structured Outputs | How to generate responses in a predefined format |
| JSON | How to represent structured information |
| JSON Schema | How to define the expected output structure |
| Pydantic | How to validate structured data |
| LLM Integration | How to connect Python applications with LLMs |
| Ollama | How to run AI models locally |

## 🛠️ Tech Stack

- Python
- Ollama
- Llama 3.2
- Pydantic
- Streamlit
- JSON

## ⚙️ How It Works

1. User enters unstructured text.
2. System Prompt defines the AI's behaviour.
3. User Prompt provides the information to analyse.
4. Llama 3.2 processes the text.
5. AI generates structured JSON.
6. Pydantic validates the response.
7. Streamlit displays the extracted information.

## 📂 Project Structure

```text
ai-information-extractor/
│
├── main.py
├── extractor.py
├── prompts.py
├── models.py
├── requirements.txt
├── README.md
├── sample_input.txt
└── .gitignore
```

## 🚀 Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-information-extractor.git
```

### 2. Navigate to the project

```bash
cd ai-information-extractor
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the LLM

Install Ollama and run:

```bash
ollama pull llama3.2
```

### 5. Run the application

```bash
streamlit run main.py
```

## 💡 Example Input

```text
My name is Rahul Kumar.

I am pursuing B.E. in Information Science.

I know Python, SQL, Machine Learning and FastAPI.

I live in Bangalore, Karnataka.
```

## 📤 Example Structured Output

```json
{
    "name": "Rahul Kumar",
    "education": "B.E. Information Science",
    "skills": [
        "Python",
        "SQL",
        "Machine Learning",
        "FastAPI"
    ],
    "location": "Bangalore, Karnataka"
}
```

*The actual output depends on the information provided.*

## 📚 My Learning Journey

I believe learning technology is not just about understanding concepts but also about implementing them.

Every day, I am learning new AI concepts and converting that knowledge into practical projects.

My goal is to become an AI Engineer, develop real-world applications and secure a good internship opportunity.

This project is another step towards that goal.

## 👨‍💻 About Me

**Likhith R**

5th Semester – Information Science and Engineering (ISE)

Don Bosco Institute of Technology (DBIT), Bengaluru, Karnataka.

Aspiring AI Engineer | Python Developer | AI & ML Enthusiast

Currently exploring:

- Artificial Intelligence
- Machine Learning
- Large Language Models
- Natural Language Processing
- Generative AI
- AI Agents

**Learning. Building. Improving. Every Single Day. 🚀**

---

⭐ If you find this project interesting, consider giving it a star!
