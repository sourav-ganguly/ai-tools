# ai-tools

## LangChain

### Document Loading
- [1.DocumentLoader.ipynb](start-langchain/1.DocumentLoader.ipynb)
  - Loading PDFs with `PyPDFLoader`
  - Loading web pages with `WebBaseLoader`
  - Loading Wikipedia articles with `WikipediaLoader`

### Text Splitting
- [2.TextSplitter.ipynb](start-langchain/2.TextSplitter.ipynb)
  - Splitting PDF text into chunks with `RecursiveCharacterTextSplitter`
  - Splitting HTML from a URL by headers and enforcing a chunk size
  - Splitting JSON (LangChain OpenAPI spec) with `RecursiveJsonSplitter`, returning chunks as `Document` objects
