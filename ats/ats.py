from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_pdfmuse import PdfmuseLoader
from pydantic import BaseModel, Field

class BulletFix(BaseModel):
    Weak_bullet: str = Field(description="the exact line of resume that need woork")
    actionable_fix: str = Field(description="The exact improvement suggested for that line")


# output will be dictionry score, reason and improvement

class Parameters(BaseModel):
    skills_keywords_score: int = Field(description="Does the resume use the exact skills and words from the job post?")
    work_relevance_score: int = Field(description="Do past jobs or projects match what the role needs?")
    numbers_result_score: int = Field(description="Is work proven with numbers?")
    action_word_score: int = Field(description="Do bullet points start with strong action words?")
    layout_sections_score: int = Field(description="Are standard headings used?")
    grammar_spelling_score: int = Field(description="Are there spelling mistakes or broken words?")
    length_clarity_score: int = Field(description="Is it short, clear, and easy to scan?")
    missing_keywords: list[str] = Field(description="Exact skills from the job post that are missing.")
    High_Priority: list[str] = Field(description="Missing keywords explicitly required or essential in the job description.")
    Medium_Priority: list[str] = Field(description="Missing keywords described as preferred or beneficial.")
    Low_Priority: list[str] = Field(description="Missing keywords listed as optional or additional skills.")
    bullet_feedback: list[BulletFix] = Field(description="A list of weak bullet points and actionable improvements.")


# pydantic always give the data in dictionary format thast is json format

prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are an ATS resume analyzer.
    Compare the user resume with the selected job description.
    Evaluate all seven categories.
    Give scores between 0-100 in percentage.
    Identify missing keywords.
    Suggest fixes for weak bullet points.
    """),

    ("human", """
    This is my resume: {all_doc}

    Give me the ATS score of my resume
    according to my job description: {job_description}
    """)
])

# this is main excutable ats code
def ats():
    llm = ChatOpenAI(model="gpt-4.1-mini")


    resume_path = input("pelease enter your resume")

    docs = PdfmuseLoader(resume_path).load()
    all_doc = " ".join(docs.page_content for docs in docs)

    job_description = input("Please enter your job description:")
    chains = prompt | llm.with_structured_output(Parameters)

    response = chains.invoke({
        "all_doc": all_doc,
        "job_description": job_description
    })

    scores = [
        response.skills_keywords_score,
        response.work_relevance_score,
        response.numbers_result_score,
        response.action_word_score,
        response.layout_sections_score,
        response.grammar_spelling_score,
        response.length_clarity_score
    ]

    print(response)

    average_score = sum(scores) / len(scores)

    print("ATS Score:", round(average_score, 2))