# AI-Powered LinkedIn Post Generator

## Project Overview

AI-Powered LinkedIn Post Generator is an intelligent web application that automatically creates professional LinkedIn posts using Google Gemini and LangChain.

Users can enter a topic and select a preferred language. The AI system analyzes the topic, identifies its category, and routes the request to a specialized writer tool to generate a relevant LinkedIn post.

The application uses a Streamlit interface to provide a simple and interactive user experience.

## Technologies Used

- Python
- LangChain
- Google Gemini API
- LLM Tool Calling
- Streamlit
- Python-dotenv

## Key Features

- Generate professional LinkedIn posts from any topic.
- Automatically classify topics into Tech or General categories.
- Use specialized writer tools for different content categories.
- Support multiple languages, including English and Bengali.
- Generate short and engaging LinkedIn posts.
- Include a question or Call-to-Action (CTA) at the end.
- Display and copy generated content.
- Download generated posts as text files.

## System Architecture

```text
           User Input
               |
               v
      Topic + Language
               |
               v
        LangChain Router
               |
               v
       Gemini LLM Analysis
               |
         +-----+-----+
         |           |
         v           v
     Tech Topic   General Topic
         |           |
         v           v
    Tech Writer   General Writer
       Tool          Tool
         |           |
         +-----+-----+
               |
               v
        Google Gemini LLM
               |
               v
       Generated LinkedIn Post
               |
               v
        Streamlit Interface
```

## Agent Workflow and Routing Logic

The application uses LangChain tool calling to determine which specialized writer should handle the user's topic.

### 1. User Input

The user provides:
- A topic for the LinkedIn post.
- A preferred output language.

Example:

```text
Topic: Artificial Intelligence in Healthcare
Language: English
```

### 2. Topic Classification

The router LLM analyzes the input topic and determines whether it belongs to the Tech or General category.

**Tech Category:**
- Artificial Intelligence
- Machine Learning
- Deep Learning
- Data Science
- Software Development
- Programming
- Cloud Computing

**General Category:**
- Leadership
- Time Management
- Career Development
- Personal Growth
- Communication Skills
- Motivation
- Productivity

### 3. Conditional Tool Routing

Based on the classification, the router selects one of two specialized tools.

| Tool | Responsibility |
|---|---|
| `tech_writer_tool` | Generates technology-related LinkedIn posts |
| `general_writer_tool` | Generates general professional and personal development posts |

The tools are implemented using LangChain's `@tool` decorator.

### 4. Content Generation

The selected writer tool sends a specialized prompt to Google Gemini.

The generated post follows these guidelines:

- 2–4 short professional paragraphs.
- Relevant and engaging content.
- Clear and natural language.
- Appropriate for LinkedIn audiences.
- Ends with a question or Call-to-Action (CTA).

### 5. Final Output

The generated LinkedIn post is displayed in the Streamlit application. Users can copy or download the content.

## LangChain Implementation

The project uses the following LangChain components:

| Component | Purpose |
|---|---|
| `ChatGoogleGenerativeAI` | Connects the application to Google Gemini |
| `@tool` | Converts Python writer functions into LangChain tools |
| `bind_tools()` | Makes the tools available to the router LLM |
| `tool_calls` | Identifies which tool the LLM wants to execute |
| `invoke()` | Executes LLM requests and selected tools |

The routing process is implemented using LLM-based conditional tool selection.

**Note:** The project uses a tool-calling workflow with specialized writer tools. It does not use LangGraph or a fully autonomous multi-step agent framework.

## Example Demonstrations

### Example 1: Tech Category

**Input:**

```text
Topic: AI in Healthcare
Language: English
```

**Expected Routing:**

`tech_writer_tool`

The system generates a professional LinkedIn post discussing AI applications in healthcare.

### Example 2: General Category

**Input:**

```text
Topic: Importance of Time Management
Language: Bengali
```

**Expected Routing:**

`general_writer_tool`

The system generates a Bengali LinkedIn post about time management and professional productivity.

## Project Structure

```text
AI-LinkedIn-Post-Generator/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Sa-Fi/AI-LinkedIn-Post-Generator.git
cd AI-LinkedIn-Post-Generator
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create a `.env` file in the project root directory:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Never upload your `.env` file or API key to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## Requirements

The `requirements.txt` file should contain:

```text
streamlit
langchain
langchain-google-genai
python-dotenv
```

## Future Improvements

- Multiple writing styles: Professional, Inspirational, Storytelling, and Educational.
- Automatic hashtag generation.
- AI-powered post improvement.
- Post quality and engagement analysis.
- Post history using SQLite.
- Additional language support.
- Integration with LinkedIn APIs where permitted.

## Conclusion

The AI-Powered LinkedIn Post Generator demonstrates how Large Language Models and LangChain tool calling can be used to build an intelligent content generation application.

By combining topic classification, conditional routing, specialized writer tools, and Google Gemini, the system generates relevant LinkedIn posts in different languages through an interactive Streamlit interface.