import streamlit as st
from groq import Groq

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="ResumeTailor AI",
    page_icon="📄",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #0f172a 0%,
        #172554 50%,
        #312e81 100%
    );
}

.main-title {
    text-align: center;
    font-size: 48px;
    font-weight: 800;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    font-size: 18px;
    color: #cbd5e1;
    margin-bottom: 35px;
}

.section-title {
    font-size: 24px;
    font-weight: 700;
    margin-top: 20px;
}

.stTextArea textarea {
    background-color: #111827;
    color: white;
}

.stTextInput input {
    background-color: #111827;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">📄 ResumeTailor AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-powered resume & cover letter optimizer'
    '</div>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# API
# --------------------------------------------------

# IMPORTANT:
# Put your Groq API key in Streamlit secrets.
#
# .streamlit/secrets.toml
#
# GROQ_API_KEY = "your_api_key_here"

client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("⚙️ Settings")

    mode = st.radio(
        "Choose what you want to generate:",
        [
            "Resume Tailoring",
            "Cover Letter"
        ]
    )

    tone = st.selectbox(
        "Writing Tone",
        [
            "Professional",
            "Confident",
            "Concise",
            "Friendly"
        ]
    )

    experience_level = st.selectbox(
        "Experience Level",
        [
            "Student / Fresher",
            "Intern",
            "Entry Level",
            "Experienced"
        ]
    )

    st.markdown("---")

    st.info(
        "💡 Tip: Use a complete job description "
        "for better keyword matching."
    )


# --------------------------------------------------
# INPUTS
# --------------------------------------------------

col1, col2 = st.columns(2)

with col1:

    st.subheader("📄 Your Resume")

    resume = st.text_area(
        "Paste your resume here",
        height=500,
        placeholder="""Example:

John
Bengaluru, India

Education:


Skills:


Projects:


..."""
    )


with col2:

    st.subheader("💼 Job Description")

    job_description = st.text_area(
        "Paste the job description here",
        height=500,
        placeholder="""Example:

We are looking for a Python AI/ML Intern.

Requirements:
- Python
- Machine Learning
- SQL
- Flask
- REST APIs
- Git
- Problem solving
- Data structures

Responsibilities:
...
"""
    )


# --------------------------------------------------
# GENERATE BUTTON
# --------------------------------------------------

st.markdown("---")

generate = st.button(
    "🚀 Tailor My Resume",
    use_container_width=True
)


# --------------------------------------------------
# LLM FUNCTION
# --------------------------------------------------

def generate_response(prompt):

    response = client.chat.completions.create(

        model="openai/gpt-oss-120b",

        messages=[
            {
                "role": "system",
                "content": """
You are an expert ATS resume optimization assistant.

Your job is to help candidates tailor their resume
to a specific job description.

IMPORTANT RULES:

1. Never invent experience.
2. Never invent projects.
3. Never invent skills the candidate does not have.
4. Never create fake companies or job positions.
5. Only improve wording using information already
   present in the candidate's resume.
6. Identify important keywords from the job description.
7. Improve ATS compatibility.
8. Keep the content professional and concise.
9. Preserve factual accuracy.
10. Explain what was changed.

When information is missing, clearly say that it
is missing instead of making it up.
"""
            },
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.3
    )

    return response.choices[0].message.content.strip()


# --------------------------------------------------
# RESUME TAILORING
# --------------------------------------------------

if generate:

    if not resume.strip():

        st.error("⚠️ Please paste your resume.")

    elif not job_description.strip():

        st.error("⚠️ Please paste the job description.")

    else:

        with st.spinner("🤖 Analyzing your resume and job description..."):

            if mode == "Resume Tailoring":

                prompt = f"""
Tailor the following resume for the job description.

CANDIDATE EXPERIENCE LEVEL:
{experience_level}

DESIRED TONE:
{tone}

RESUME:
----------------
{resume}
----------------

JOB DESCRIPTION:
----------------
{job_description}
----------------

Return the result using exactly these sections:

## 1. ATS MATCH SCORE

Give an estimated score from 0-100.

Explain the score briefly.

## 2. IMPORTANT JOB KEYWORDS

List the most important technical skills,
tools, qualifications and keywords found
in the job description.

For each keyword say:

- Present in resume
- Partially present
- Missing

## 3. TAILORED RESUME

Rewrite the resume to better match the job.

Improve:

- Professional summary
- Skills
- Project descriptions
- Bullet points
- Action verbs
- Relevant keywords

Do NOT invent anything.

## 4. IMPROVEMENTS MADE

Explain the major changes you made.

## 5. MISSING SKILLS

List important requirements from the job
description that are not supported by the resume.

Do not suggest pretending to have these skills.
"""

            else:

                prompt = f"""
Create a professional cover letter based on
the candidate's resume and the job description.

EXPERIENCE LEVEL:
{experience_level}

TONE:
{tone}

RESUME:
----------------
{resume}
----------------

JOB DESCRIPTION:
----------------
{job_description}
----------------

Create a concise cover letter that:

- Introduces the candidate
- Connects their real skills to the job
- Mentions relevant projects
- Shows enthusiasm
- Uses keywords naturally
- Sounds human rather than AI-generated
- Does NOT invent experience
- Does NOT invent achievements

After the cover letter, provide:

## Why this works

Give 3-5 short points explaining how the
letter matches the job description.
"""

            result = generate_response(prompt)

        # --------------------------------------------------
        # OUTPUT
        # --------------------------------------------------

        st.markdown("---")

        st.subheader("✨ AI Result")

        st.markdown(result)

        # --------------------------------------------------
        # DOWNLOAD
        # --------------------------------------------------

        st.download_button(
            label="⬇️ Download Result",
            data=result,
            file_name="resume_tailored_result.txt",
            mime="text/plain",
            use_container_width=True
        )