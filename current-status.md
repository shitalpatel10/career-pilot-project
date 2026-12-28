# Current Status: 1. Document Loading (Beginner Roadmap)

**What is Document Loading?**
Before AI can read your files (like PDFs or Word docs), Python needs to open them and pull out the text. That is all Document Loading means.

> Do NOT make these changes in the current project, create a separate practice area.

---

## Step 0: Tiny Setup (5 mins)

- Have **1 normal PDF** ready (your resume works great)

---

## Step 1: Read 1 PDF *(Already in `ragimple.ipynb`)*

- **What you are learning:** How to open 1 PDF and see what Python gives you back.
- **Tool:** `PyPDFLoader` (the simplest PDF reader)
- **What it returns:** A list of pages. Every page has 2 simple parts:
   - `page_content` -> the actual text on that page
   - `metadata` -> basic info (file name, page number)
- **Practice Task:**
   - Import `PyPDFLoader` from `langchain_community.document_loaders`
   - Pass your PDF path to `PyPDFLoader(...)` and call `.load()`
   - Print how many pages it has (`len(docs)`)
   - Print the text of page 1 (`docs[0].page_content`)
   - Print the info of page 1 (`docs[0].metadata`)

---

## Step 2: Read a Whole Folder of PDFs *(Already in `ragimple.ipynb`)*

- **Why:** In real projects, you have many PDFs, not just 1.
- **Tool:** `DirectoryLoader` (it checks a folder and runs `PyPDFLoader` on every PDF inside)
- **Practice Task:**
   - Have 2 or 3 PDFs ready (can even be inside subfolders)
   - Import `DirectoryLoader` from `langchain_community.document_loaders`
   - Pass your folder path, `glob="**/*.pdf"`, `loader_cls=PyPDFLoader`, and `recursive=True`
   - Call `.load()` and print the total number of pages loaded across all files

---

## Step 3: Read a Multi-Column PDF (`PyMuPDFLoader`)

- **Why:** `PyPDFLoader` can scramble text when a PDF has 2 columns (like most resumes).
- **Tool:** `PyMuPDFLoader` (reads text in proper column order and gives extra info)
- **Install:** `pip install pymupdf`
- **Practice Task:**
   - Import `PyMuPDFLoader` from `langchain_community.document_loaders`
   - Load your resume PDF with `PyPDFLoader(...).load()` and print `docs[0].page_content`
   - Load the **same** PDF with `PyMuPDFLoader(...).load()` and print `docs[0].page_content`
   - Compare both outputs to see which keeps the column order clean
   - Print `docs[0].metadata` from `PyMuPDFLoader` to see the extra info it gives

---

## Step 4: Read a PDF with Tables (`PDFPlumberLoader`)

- **Why:** Normal PDF readers mash table columns together into messy lines.
- **Tool:** `PDFPlumberLoader` (built to keep table rows and columns aligned)
- **Install:** `pip install pdfplumber`
- **Practice Task:**
   - Have a PDF that contains a table (like a marksheet, invoice, or report)
   - Import `PDFPlumberLoader` from `langchain_community.document_loaders`
   - Load the PDF with `PDFPlumberLoader(...).load()`
   - Print `docs[0].page_content` and compare it against `PyPDFLoader` on the same table

---

## Step 5: Load Text, CSV, and Word Files

- **Why:** Real projects rarely have only PDFs — you also get `.txt`, `.csv`, or `.docx` files.
- **Tools:**
   - `.txt` -> `TextLoader`
   - `.csv` -> `CSVLoader` (turns each row into 1 item)
   - `.docx` -> `Docx2txtLoader` (`pip install docx2txt`)
- **Practice Task:**
   - Pick **1** file type (`.txt`, `.csv`, or `.docx`)
   - Import its loader from `langchain_community.document_loaders`
   - Call `.load()` and print `len(docs)`
   - Print `docs[0].page_content` and `docs[0].metadata`

---

## Step 6: Add Your Own Labels (`metadata`)

- **Why:** When you load 50 files later, labels help you filter them (example: `"type": "resume"` vs `"type": "certificate"`).
- **How:** `doc.metadata` is a normal Python dictionary, so you can add new keys to it.
- **Practice Task:**
   - Load any file using any loader above into `docs`
   - Loop through it: `for doc in docs:`
   - Add a custom label: `doc.metadata["type"] = "resume"`
   - Add a character count: `doc.metadata["length"] = len(doc.page_content)`
   - Print `docs[0].metadata` to verify your new labels are saved

---

## Step 7: Handle Scanned / Photo PDFs (Do This Last)

- **Why:** If a PDF is a scanned photo (you cannot highlight text with your mouse), `PyPDFLoader` returns empty text `""`.
- **Tool:** `UnstructuredPDFLoader` with image-to-text reading (OCR)
- **Practice Task:**
   - Load a scanned PDF with `PyPDFLoader` and print `docs[0].page_content` to confirm it is empty
   - Install `unstructured` (`pip install "unstructured[pdf]"`)
   - Load the same file with `UnstructuredPDFLoader(path, strategy="ocr_only").load()`
   - Print `docs[0].page_content` to see the extracted text
