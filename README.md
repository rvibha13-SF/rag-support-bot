# RAG Support Bot

A small RAG (Retrieval-Augmented Generation) project that answers customer support questions from a knowledge base instead of guessing.

## How it works

1. Turn support facts into embeddings (numbers that capture meaning)
2. Find the closest facts to the question with Chroma
3. Send those facts and the question to Gemini, which writes the answer

## Built with

- Python
- LangChain
- Chroma
- sentence-transformers (MiniLM)
- Google Gemini API

## Credits

Based on the RAG example by Srinivas Rao: https://github.com/srinipusuluri/rag_code_dec19. The answer model was changed from GPT-2 to Gemini.



