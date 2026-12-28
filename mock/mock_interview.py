
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()

from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_pdfmuse import PdfmuseLoader
from pydantic import BaseModel, Field


class Resume_feedback(BaseModel):
    FeedBack_Number: list[int] = Field(description="feedback Number")
    category_of_feedback: str = Field(description="Category of FeedBack")
    description_of_feedback: str = Field(description="Description about FeedBack")


job_roles = {
    "Python Developer": "Develop applications using Python, OOP, APIs, and databases.",
    "Generative AI Engineer": "Build AI applications using LLMs, Prompt Engineering, LangChain, and RAG.",
    "Machine Learning Engineer": "Develop and train ML models using Python and machine learning algorithms.",
    "Data Analyst": "Analyze data using Python, SQL, Excel, and visualization tools.",
    "AI/ML Intern": "Assist in developing AI/ML solutions using Python, data analysis, and machine learning."
}


# global scope = the things you want to access in the entire file and all functions should be written directly 
# local scope = the things declared inside a body(functions, class etc )
# Create message history


def mock():
    llm = ChatOpenAI(model="gpt-4.1-mini")
    print(job_roles)
    selected_role = input("Please enter your preferred job role: ")
    
    chat_history = []

    prompt = ChatPromptTemplate.from_messages([
        ("system", f"""
        You are a mock interview assistant for the following job description:
        {job_roles[selected_role]}

        Ask exactly 5 questions based on the resume and job description.
        Give more focus to the job description, followed by the resume.

        Ask only one question at a time.

        If the user's answer is too short or unclear, ask the user to
        provide a proper and more detailed answer.

        Before generating the next question, evaluate whether the
        current answer is good and clear.

        If the answer is satisfactory, immediately generate the next question.
        After evaluating each answer, return one status:
        -completed: if the answer is satisfactory.
        - clarification: if the answer needs more detail.
        Always include the status in this format:
        Status: completed
        or
        Status: clarification
        Follow the same process for all 5 questions.
        Ask for clarification only when necessary.

        Rule:
        After the final answer, provide final feedback.
        Always provide feedback for all five categories.

        Output your response using ONLY this exact format:

        Technical Feedback: "Write detailed feedback here"

        Communication and Language Feedback: "Write detailed feedback here"

        Behavioral and Soft Skills Feedback: "Write detailed feedback here"

        Impact and Result Feedback: "Write detailed feedback here"

        Formatting Feedback: "Write detailed feedback here"
        """),

        ("human", """
        Please enter your preferred job role: {selected_role}

        Here is my resume:
        {all_doc}

        Start my mock interview.
        Ask the first question.
        """),

        MessagesPlaceholder(variable_name="chat_history"),
    ])
    resume_path = input("Enter your resume file path: ")

    docs = PdfmuseLoader(resume_path).load()

    all_doc = " ".join(docs.page_content for docs in docs)


    chain = prompt | llm

    response = chain.invoke({
        "chat_history": chat_history,
        "selected_role": job_roles[selected_role],
        "all_doc": all_doc
    })

    chat_history.append(response)

    print("AI:", response.content)

    # Run the interview loop exactly 5 times
    question_count = 0

    while question_count < 5:

        user_answer = input("Your answer: ")

        chat_history.append(HumanMessage(content=user_answer))

        question_count += 1

        response = chain.invoke({
            "chat_history": chat_history,
            "selected_role": job_roles[selected_role],
            "all_doc": all_doc
        })

        chat_history.append(response)

        print("AI:", response.content)

    chat_history.append(
        HumanMessage(content="Now give me my final interview feedback.")
    )

    chains = prompt | llm.with_structured_output(Resume_feedback)

    response = chains.invoke({
        "chat_history": chat_history,
        "selected_role": job_roles[selected_role],
        "all_doc": all_doc
    })

    print("AI:", response)

