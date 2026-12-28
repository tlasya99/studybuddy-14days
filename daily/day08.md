# Day 08 – Document Loading and Summarisation

## Objective
To load PDF, text files and web pages into StudyBuddy and summarise the content using Stuff and Map-Reduce methods.

## 1. Document Loading

Loaded three documents:

- PDF: `my_notes.pdf`
- Text file: `my_notes.txt`
- Web page: Large Language Model – Wikipedia

**Document counts:**
- PDF Documents: 1
- Web Documents: 1
- Text Documents: 1

Metadata was printed to identify the source and details of each document.

## 2. Stuff Method

The Stuff method combines the available document content into one prompt and sends it to the language model to generate a summary.

Used this method to summarise the Wikipedia page.

## 3. Map-Reduce Method

The Map-Reduce method first summarises individual document pages and then combines those summaries into a final summary.

Used this method to summarise the PDF document.

## 4. Comparison

- Stuff method is simple and generally faster for short documents because it uses one summarisation call.
- Map-Reduce is useful for longer documents because it processes content in smaller parts before combining the results.
- Map-Reduce can provide a more complete summary of lengthy documents, but it may require more processing time and model calls.

## 5. StudyBuddy Integration

Created `studybuddy/loaders.py` with the `load_all(folder)` function to load all PDF and text files from the data folder.

Added `summarise_chain` to `studybuddy/chains.py`.

Updated `app.py` by adding a **Summarise my notes** button. The application now loads notes and displays their AI-generated summary.

## 6. Tools Used

- Python
- LangChain
- Streamlit
- PyPDF
- BeautifulSoup
- Large Language Model

## Result

Successfully loaded PDF, text and web documents, tested Stuff and Map-Reduce summarisation, and integrated the note summarisation feature into the StudyBuddy application.