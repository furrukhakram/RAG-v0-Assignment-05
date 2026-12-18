
from pathlib import Path            #helps Python work with file and folder locations.
from pypdf import PdfReader         #open PDF files and extract their contents


def load_pdf(file_path: Path) -> dict:                              #file_path represents the PDF location.
    """Extract text and basic information from a PDF file."""       #Path indicates the expected input type.dict indicates that the function returns a dictionary

    reader = PdfReader(file_path)                                   #Python opens the specified PDF.

    pages_text = []

    for page in reader.pages:                      #It visits every page, extracts its text and adds that  text to a list.
        text = page.extract_text() or ""
        pages_text.append(text)

    full_text = "\n".join(pages_text)           #combines the text from all pages into one continuous string, separating pages with newlines.

    return {                                        # Original PDF filename,--Number of pages,--Extracted document text
        "source": file_path.name,
        "page_count": len(reader.pages),
        "text": full_text
    }
def load_all_pdfs(documents_folder: Path) -> list:          #Looks inside your Documents folder--Finds every file ending in .pdf--Calls load_pdf() for each file--Stores the extracted information in a list.--Returns all loaded documents.
    """Load all PDF documents from a folder."""

    documents = []

    for pdf_file in sorted(documents_folder.glob("*.pdf")):
        document = load_pdf(pdf_file)
        documents.append(document)

    return documents
