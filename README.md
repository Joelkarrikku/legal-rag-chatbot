# Legal Chatbot using Retrieval-Augmented Generation (RAG)

## 1. Project Overview
This project implements a lightweight **Legal Question Answering Chatbot** using a **Retrieval-Augmented Generation (RAG)** approach.  
The chatbot answers legal-related queries by retrieving relevant information from a small corpus of legal documents and generating responses strictly grounded in the retrieved content.

The system prioritizes **accuracy, transparency, and avoidance of hallucinated answers**, making it suitable for legal-domain applications.

---

## 2. Problem Statement
Legal information is often scattered across lengthy documents such as acts, regulations, and court judgments.  
Manually searching these documents is time-consuming and inefficient.

This project addresses the problem by building a chatbot that:
- Retrieves relevant legal document excerpts
- Answers user queries based only on retrieved content
- Avoids unverified or hallucinated responses

---

## 3. System Architecture
User Query
↓
Text Vectorization (Bag-of-Words)
↓
Cosine Similarity Matching
↓
Relevant Legal Document Chunks
↓
Grounded Legal Response


---

## 4. Approach Overview
The chatbot follows a classical RAG pipeline:
1. Legal documents are ingested from PDF and TXT files.
2. Documents are split into smaller text chunks.
3. Each chunk is vectorized using a Bag-of-Words representation.
4. User queries are vectorized using the same technique.
5. Cosine similarity is used to retrieve the most relevant chunks.
6. Responses are generated strictly from retrieved legal context.

This ensures all answers are **traceable and grounded**.

---

## 5. Technologies Used
- **Python**
- **PyPDF2** – PDF document parsing
- **Pure Python collections & math**
- **Bag-of-Words vectorization**
- **Cosine similarity**
- **Command-line interface**

(No heavy ML or deep learning libraries are used.)

---

## 6. Project Structure
legal-rag-chatbot/
│── data/ # Legal documents (PDF / TXT)
│── ingest.py # Document loading & chunking
│── embed_store.py # Vector creation
│── chatbot.py # Chatbot interaction
│── LEGAL_RAG_CHATBOT.md


---

## 7. Setup Instructions

### Step 1: Install Dependency
```bash
pip install PyPDF2

python ingest.py
Loaded 5 documents
Created 120 text chunks

python embed_store.py
Text vectors created successfully

python chatbot.py
Type a legal question or exit to quit.

8. Sample Legal Queries

What are consumer rights under Indian law?

What is a breach of contract?

What are employee termination rules?

Can a consumer get a refund for defective products?

What legal remedies are available for contract disputes?
Formats supported:

PDF

TXT

10. Output

Retrieved legal document excerpts

Grounded response based strictly on retrieved content

No external knowledge or hallucinated answers

11. Observations

The chatbot retrieves relevant legal context for common legal questions.

Lightweight implementation ensures fast response time.

Retrieval accuracy improves with well-structured legal documents.

System remains stable on low-resource machines.

12. Limitations

Responses are extractive, not generative

Keyword-based similarity may miss semantic matches

No confidence scoring or citation formatting

13. Future Improvements

Integration of transformer-based semantic embeddings

LLM-based answer generation with citations

Evaluation metrics for retrieval accuracy

Web-based or API deployment

14. Conclusion

This project demonstrates a complete and reliable Retrieval-Augmented Generation pipeline for legal question answering.
By focusing on grounded responses, system transparency, and reproducibility, the chatbot provides a strong foundation for advanced legal AI systems.
