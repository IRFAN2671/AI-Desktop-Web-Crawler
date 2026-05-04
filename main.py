from crawler import crawl_directory
from indexer import build_inverted_index
from search import compute_tf_idf

# For LLM Answering
from transformers import pipeline

qa_pipeline = pipeline("question-answering")

def rag_answer(query, top_docs):
    context = " ".join(top_docs)
    result = qa_pipeline(question=query, context=context)
    return result['answer']

# CRAWLING
directory = input("Enter directory path to crawl: ")
docs = crawl_directory(directory)

print("Building inverted index...")
index, doc_lengths = build_inverted_index(docs, stemming=True)

while True:
    query = input("\nEnter your search query (or type 'exit'): ")
    if query == 'exit':
        break

    tfidf_scores = compute_tf_idf(index, query, doc_lengths, len(docs))
    sorted_docs = sorted(tfidf_scores.items(), key=lambda x: x[1], reverse=True)
    
    print("\nTop Matching Documents:")
    for doc, score in sorted_docs[:5]:
        print(f"{doc} - Score: {score:.4f}")

    top_k_docs = [docs[doc] for doc, _ in sorted_docs[:3]]
    answer = rag_answer(query, top_k_docs)
    print("LLM Answer:", answer)
