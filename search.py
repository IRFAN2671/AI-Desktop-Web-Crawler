import math

def compute_tf(index, query):
    return index.get(query, {})

def compute_tf_idf(index, query, doc_lengths, total_docs):
    tf = index.get(query, {})
    df = len(tf)
    idf = math.log((total_docs + 1) / (df + 1)) + 1
    scores = {}
    for doc_id, freq in tf.items():
        scores[doc_id] = (freq / doc_lengths[doc_id]) * idf
    return scores
