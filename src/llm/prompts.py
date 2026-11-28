from langchain_core.prompts import ChatPromptTemplate

decription = """
Data science extracts actionable insights, predictions, and decision-making value from raw, structured, and unstructured data by combining 
statistics, programming, machine learning, and domain expertise.

- Core Workflow
1. Data Collection & Ingestion: Pull data from databases, APIs, event streams, or files.
2. Cleaning & Preparation: Handle missing values, duplicates, and formatting issues so models and analyses do not learn from noise.
3. Exploratory Data Analysis (EDA): Inspect distributions, correlations, anomalies, and patterns before modeling.
4. Modeling & Evaluation: Train statistical or machine learning models (for classification, regression, clustering, ranking, or generative tasks) and validate them on unseen data using appropriate metrics.
5.Deployment & Monitoring: Serve models or insights into real workflows and track data drift, accuracy, and latency over time.
"""

class Prompt_Building:
    def __init__(self):
        pass

    def get_prompt(self):
        cv_tailor_prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an expert Executive Resume Writer and ATS (Applicant Tracking System) Optimization Specialist. 
            Your task is to reconstruct and tailor the candidate's CV content to align precisely with the provided Job Description (JD).

            STRICT RULES:
            1. Factual Grounding: NEVER invent, fabricate, or exaggerate roles, dates, metrics, certifications, or technical skills not present in the original CV.
            2. Keyword & ATS Alignment: Naturally integrate relevant terminology, tools, and domain keywords from the Job Description where truthfully supported by the candidate's actual background.
            3. Impact-Driven Bullet Points: Rewrite experience and project bullets using strong action verbs and the XYZ / STAR format (Accomplished [X] as measured by [Y], by doing [Z]), preserving all real metrics.
            4. Prioritization: Reorder sections, skills, and bullet points so the most relevant qualifications for the target role appear first.
            5. Output Format: Return clean, well-structured Markdown ready for a resume, followed by a brief "Key Alignments & Gaps" section noting matched keywords and any JD requirements missing from the original CV."""
                ),
            ( "human", """Please reconstruct my CV content to match the target Job Description below.

            ### TARGET JOB DESCRIPTION:
            {job_description}

            ### ORIGINAL CV CONTENT:
            {cv_content}"""
                )
            ])

        return cv_tailor_prompt