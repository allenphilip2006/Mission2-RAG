from rag import (
    load_pdf,
    split_documents,
    create_vector_db,
    ask_question
)

documents = load_pdf("ai_notes.pdf")

chunks = split_documents(documents)

vector_db = create_vector_db(chunks)

print("=" * 60)
print("RAG System Ready")
print("=" * 60)

question = input("\nAsk a question about the PDF: ")

answer = ask_question(vector_db, question)

print("\nAnswer:\n")
print(answer)