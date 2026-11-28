from langchain_community.document_loaders import PyPDFLoader


class PDFExtracteur:
    def __init__(self, file_path):
        self.file_path = file_path

    def extract(self):
        pages = PyPDFLoader(self.file_path).load()

        return pages[0].page_content