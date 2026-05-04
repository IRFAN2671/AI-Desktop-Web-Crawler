from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
from nltk.corpus import stopwords

ps = PorterStemmer()
stop_words = set(stopwords.words('english'))

def preprocess(text, stemming=False):
    tokens = word_tokenize(text.lower())
    if stemming:
        tokens = [ps.stem(w) for w in tokens if w.isalpha() and w not in stop_words]
    else:
        tokens = [w for w in tokens if w.isalpha() and w not in stop_words]
    return tokens

def build_inverted_index(docs, stemming=False):
    index = {}
    doc_lengths = {}
    for doc_id, content in docs.items():
        tokens = preprocess(content, stemming)
        doc_lengths[doc_id] = len(tokens)
        for token in tokens:
            index.setdefault(token, {}).setdefault(doc_id, 0)
            index[token][doc_id] += 1
    return index, doc_lengths
