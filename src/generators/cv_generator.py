from langchain_core.output_parsers import StrOutputParser


class CVGenerator:
    """Orchestrates prompt + LLM execution to produce tailored CV Markdown."""

    def __init__(self, prompt_builder, llm_model):
        self.prompt = prompt_builder.get_prompt()
        self.model = llm_model.get_model()
        self.chain = self.prompt | self.model | StrOutputParser()

    @staticmethod
    def _format_pages(pages) -> str:
        """Normalize extracted PDF pages into a single string."""
        if isinstance(pages, list):
            return "\n\n".join(
                p.page_content if hasattr(p, "page_content") else str(p)
                for p in pages
            )
        return str(pages)

    @staticmethod
    def split_cv_and_analysis(full_markdown: str) -> tuple[str, str]:
        """Separate the clean resume Markdown from the 'Key Alignments & Gaps' section."""
        for marker in ("# **Key Alignments & Gaps**", "# Key Alignments & Gaps"):
            if marker in full_markdown:
                cv_part, analysis_part = full_markdown.split(marker, 1)
                return cv_part.strip(), (marker + analysis_part).strip()

        return full_markdown.strip(), ""

    def generate(self, job_description: str, pages) -> tuple[str, str]:
        """Generate tailored CV Markdown and return (cv_markdown, analysis_markdown)."""
        cv_text = self._format_pages(pages)
        raw_output = self.chain.invoke({
            "job_description": job_description,
            "cv_content": cv_text,
        })
        return self.split_cv_and_analysis(raw_output)