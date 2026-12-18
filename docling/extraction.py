from docling.document_converter import DocumentConverter
from dotenv import load_dotenv

load_dotenv()

converter = DocumentConverter()

result = converter.convert("https://arxiv.org/pdf/2408.09869")

document = result.document
markdown_output = document.export_to_markdown()
print(markdown_output)
 
