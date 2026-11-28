from extractors.pdf_extractor import PDFExtracteur
from llm.prompts import Prompt_Building, decription
from llm.groq_client import Groq_Chat_Model
from generators.cv_generator import CVGenerator
from generators.pdf_builder import PDFBuilder


if __name__ == "__main__":
    
    pdf_extracteur = PDFExtracteur("./data/input/cvs/CV_Elmahdi_Bahadia.pdf")
    pages = pdf_extracteur.extract()

    
    prompt_builder = Prompt_Building()
    llm_model = Groq_Chat_Model("openai/gpt-oss-120b")

    
    cv_generator = CVGenerator(prompt_builder=prompt_builder, llm_model=llm_model)
    cv_markdown, analysis_markdown = cv_generator.generate(
        job_description=decription,
        pages=pages,
    )

    
    pdf_builder = PDFBuilder()
    output_pdf = pdf_builder.build(
        markdown_text=cv_markdown,
        output_pdf_path="./data/output/tailored_cvs/CV_Elmahdi_Bahadia_Tailored.pdf",
    )

    print(f"Tailored CV saved to: {output_pdf}")
    if analysis_markdown:
        print("\n" + analysis_markdown)