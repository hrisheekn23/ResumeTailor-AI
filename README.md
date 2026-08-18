# 📄 ResumeTailor AI

An AI-powered Resume and Cover Letter Tailoring application built using
Python, Streamlit, and Groq's LLM API.

## 🚀 Features

- 📄 Resume tailoring based on job descriptions
- 🎯 ATS match score
- 🔑 Job keyword extraction
- ✅ Identifies matching skills
- ⚠️ Identifies missing skills
- ✍️ Improves resume bullet points
- 💼 Generates customized cover letters
- 🎨 Professional Streamlit interface
- 🤖 Powered by an LLM through Groq API

## 🛠️ Technologies Used

- Python
- Streamlit
- Groq API
- GPT-OSS-120B
- Prompt Engineering

## ⚙️ How It Works

1. Paste your resume.
2. Paste the job description.
3. Select the desired output.
4. Select the writing tone and experience level.
5. Click **Tailor My Resume**.
6. The AI analyzes the job description and compares it with the resume.
7. The application generates an optimized result.

## 📊 Output

The application provides:

- ATS Match Score
- Important Job Keywords
- Tailored Resume
- Improvements Made
- Missing Skills

For cover letters, it generates a customized professional cover letter
based on the candidate's actual experience and the job requirements.

## 🔐 API Key Setup

Create a file:

```text
.streamlit/secrets.toml