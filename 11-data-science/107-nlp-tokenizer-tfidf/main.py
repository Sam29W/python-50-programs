"""
NLP Tokenizer and TF-IDF from Scratch

Implementation of text tokenization, vocabulary building, TF-IDF vectorization,
and text preprocessing utilities from scratch.
"""

import re
import string
import math
from collections import Counter, defaultdict
from typing import List, Dict, List, Set, Tuple, Optional
from dataclasses import dataclass
from collections import Counter
import numpy as np


@dataclass
class Token:
    """Token with metadata."""
    text: str
    lemma: str = ""
    pos: str = ""
    start: int = 0
    end: int = 0


class Tokenizer:
    """Base tokenizer interface."""

    def tokenize(self, text: str) -> List[str]:
        raise NotImplementedError


class WhitespaceTokenizer(Tokenizer):
    """Simple whitespace tokenizer."""

    def tokenize(self, text: str) -> List[str]:
        return text.split()


class RegexTokenizer(Tokenizer):
    """Regex-based tokenizer."""

    def __init__(self, pattern: str = r'\b\w+\b'):
        self.pattern = re.compile(pattern)

    def tokenize(self, text: str) -> List[str]:
        return self.pattern.findall(text.lower())


class WordPunctTokenizer(Tokenizer):
    """Tokenizer that separates words and punctuation."""

    def tokenize(self, text: str) -> List[str]:
        # Split on whitespace and punctuation
        tokens = []
        current = ""

        for char in text:
            if char.isspace() or char in string.punctuation:
                if current:
                    tokens.append(current)
                    current = ""
                if char in string.punctuation:
                    tokens.append(char)
            else:
                current += char

        if current:
            tokens.append(current)

        return tokens


class BPETokenizer:
    """Byte Pair Encoding tokenizer."""

    def __init__(self, vocab_size: int = 1000):
        self.vocab_size = vocab_size
        self.vocab = {}
        self.merges = {}
        self.special_tokens = {"<PAD>": 0, "<UNK>": 1, "<BOS>": 2, "<EOS>": 3}

    def _get_stats(self, tokens: List[str]) -> Counter:
        pairs = Counter()
        for i in range(len(tokens) - 1):
            pairs[(tokens[i], tokens[i+1])] += 1
        return pairs

    def train(self, corpus: List[str], num_iterations: int = None):
        """Train BPE on corpus."""
        # Initial vocabulary: characters
        vocab = set()
        for text in corpus:
            vocab.update(text)

        # Initialize vocabulary
        vocab = {c: i for i, c in enumerate(sorted(vocab))}
        vocab.update({k: v + len(vocab) for k, v in self.special_tokens.items()})

        # Train BPE
        if num_iterations is None:
            num_iterations = self.vocab_size - len(vocab)

        for _ in range(num_iterations):
            # Count pairs
            pair_counts = self._get_stats(text)
            if not pair_counts:
                break

            # Most frequent pair
            best_pair = max(pair_counts, key=pair_counts.get)

            # Merge
            new_token = best_pair[0] + best_pair[1]
            self.merges[best_pair] = new_token

            # Update vocabulary
            vocab[new_token] = len(vocab)

            # Apply merge to corpus (simplified)

        self.vocab = vocab
        return self

    def encode(self, text: str) -> List[int]:
        """Encode text to token IDs."""
        tokens = []
        for char in text:
            tokens.append(self.vocab.get(char, self.special_tokens["<UNK>"]))
        return tokens

    def decode(self, ids: List[int]) -> str:
        """Decode token IDs to text."""
        inv_vocab = {v: k for k, v in self.vocab.items()}
        return "".join([inv_vocab.get(id, "") for id in ids])


class TokenizerPipeline:
    """Pipeline for text preprocessing."""

    def __init__(self):
        self.steps = []

    def add(self, step: Callable[[str], str]):
        self.steps.append(step)
        return self

    def process(self, text: str) -> str:
        for step in self.steps:
            text = step(text)
        return text

    def tokenize(self, text: str) -> List[str]:
        text = self.process(text)
        return text.split()


# Preprocessing functions
def lowercase(text: str) -> str:
    return text.lower()


def remove_punctuation(text: str) -> str:
    return text.translate(str.maketrans('', '', string.punctuation))


def remove_digits(text: str) -> str:
    return re.sub(r'\d+', '', text)


def remove_whitespace(text: str) -> str:
    return re.sub(r'\s+', ' ', text).strip()


def remove_stopwords(text: str, stopwords: Set[str] = None) -> str:
    if stopwords is None:
        stopwords = {"the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for", "of", "with", "by"}
    words = text.split()
    return " ".join([w for w in words if w not in stopwords])


def stem_porter(text: str) -> str:
    """Simple Porter stemmer implementation."""
    # Simplified Porter stemmer
    word = text.lower()

    # Step 1a
    if word.endswith("sses"):
        word = word[:-2]
    elif word.endswith("ies"):
        word = word[:-2]
    elif word.endswith("ss"):
        pass
    elif word.endswith("s"):
        word = word[:-1]

    # Step 1b
    if word.endswith("eed"):
        word = word[:-1]
    elif word.endswith("ed"):
        word = word[:-2]
    elif word.endswith("ing"):
        word = word[:-3]

    return word


def lemmatize_simple(text: str, lemmas: Dict[str, str] = None) -> str:
    if lemmas is None:
        lemmas = {
            "running": "run", "ran": "run", "runs": "run",
            "better": "good", "best": "good",
            "went": "go", "gone": "go", "goes": "go",
            "is": "be", "am": "be", "are": "be", "was": "be", "were": "be"
        }
    return lemmas.get(text.lower(), text)


# TF-IDF Vectorizer
class TFIDFVectorizer:
    """TF-IDF Vectorizer from scratch."""

    def __init__(self, lowercase: bool = True, stop_words: Set[str] = None,
                 ngram_range: Tuple[int, int] = (1, 1), max_features: int = None,
                 min_df: int = 1, max_df: float = 1.0):
        self.lowercase = lowercase
        self.stop_words = stop_words or set()
        self.ngram_range = ngram_range
        self.max_features = max_features
        self.min_df = min_df
        self.max_df = max_df

        self.vocabulary_ = {}
        self.idf_ = None
        self.n_docs = 0

    def _preprocess(self, text: str) -> List[str]:
        if self.lowercase:
            text = text.lower()
        # Simple tokenization
        tokens = re.findall(r'\b\w+\b', text)
        if self.stop_words:
            tokens = [t for t in tokens if t not in self.stop_words]
        return tokens

    def _get_ngrams(self, tokens: List[str]) -> List[str]:
        ngrams = []
        for n in range(self.ngram_range[0], self.ngram_range[1] + 1):
            for i in range(len(tokens) - n + 1):
                ngrams.append(" ".join(tokens[i:i+n]))
        return ngrams

    def fit(self, corpus: List[str]) -> 'TFIDFVectorizer':
        """Learn vocabulary and IDF from corpus."""
        doc_freq = Counter()
        n_docs = len(corpus)

        # Count document frequency
        for doc in corpus:
            tokens = self._preprocess(doc)
            ngrams = self._get_ngrams(tokens)
            unique_ngrams = set(ngrams)

            for ng in unique_ngrams:
                doc_freq[ng] += 1

        # Filter by min_df and max_df
        filtered = {
            ng: df for ng, df in doc_freq.items()
            if df >= self.min_df and df / n_docs <= self.max_df
        }

        # Sort by document frequency (descending)
        sorted_ngrams = sorted(filtered.items(), key=lambda x: -x[1])

        # Limit features
        if self.max_features:
            sorted_ngrams = sorted_ngrams[:self.max_features]

        # Build vocabulary
        self.vocabulary_ = {ng: i for i, (ng, _) in enumerate(sorted_ngrams)}

        # Compute IDF
        n_docs = len(corpus)
        self.idf_ = np.array([
            math.log(n_docs / (doc_freq[ng] + 1)) + 1  # Smooth IDF
            for ng, _ in sorted_ngrams
        ])

        self.n_docs = n_docs
        return self

    def transform(self, corpus: List[str]) -> np.ndarray:
        """Transform corpus to TF-IDF matrix."""
        if not self.vocabulary_:
            raise ValueError("Vectorizer not fitted")

        n_docs = len(corpus)
        n_features = len(self.vocabulary_)
        tfidf_matrix = np.zeros((n_docs, n_features))

        for i, doc in enumerate(corpus):
            tokens = self._preprocess(doc)
            ngrams = self._get_ngrams(tokens)
            term_counts = Counter(ngrams)
            total_terms = sum(term_counts.values())

            for ng, count in term_counts.items():
                if ng in self.vocabulary_:
                    idx = self.vocabulary_[ng]
                    tf = count / total_terms
                    tfidf_matrix[i, idx] = tf * self.idf_[idx]

        return tfidf_matrix

    def fit_transform(self, corpus: List[str]) -> np.ndarray:
        self.fit(corpus)
        return self.transform(corpus)

    def get_feature_names(self) -> List[str]:
        inv_vocab = {v: k for k, v in self.vocabulary_.items()}
        return [inv_vocab[i] for i in range(len(self.vocabulary_))]


class CountVectorizer:
    """Count Vectorizer (Bag of Words)."""

    def __init__(self, lowercase: bool = True, stop_words: Set[str] = None,
                 ngram_range: Tuple[int, int] = (1, 1), max_features: int = None):
        self.lowercase = lowercase
        self.stop_words = stop_words or set()
        self.ngram_range = ngram_range
        self.max_features = max_features
        self.vocabulary_ = {}

    def _preprocess(self, text: str) -> List[str]:
        if self.lowercase:
            text = text.lower()
        tokens = re.findall(r'\b\w+\b', text)
        if self.stop_words:
            tokens = [t for t in tokens if t not in self.stop_words]
        return tokens

    def _get_ngrams(self, tokens: List[str]) -> List[str]:
        ngrams = []
        for n in range(self.ngram_range[0], self.ngram_range[1] + 1):
            for i in range(len(tokens) - n + 1):
                ngrams.append(" ".join(tokens[i:i+n]))
        return ngrams

    def fit(self, corpus: List[str]) -> 'CountVectorizer':
        doc_freq = Counter()

        for doc in corpus:
            tokens = self._preprocess(doc)
            ngrams = self._get_ngrams(tokens)
            unique_ngrams = set(ngrams)
            for ng in unique_ngrams:
                doc_freq[ng] += 1

        sorted_ngrams = sorted(doc_freq.items(), key=lambda x: -x[1])
        if self.max_features:
            sorted_ngrams = sorted_ngrams[:self.max_features]

        self.vocabulary_ = {ng: i for i, (ng, _) in enumerate(sorted_ngrams)}
        return self

    def transform(self, corpus: List[str]) -> np.ndarray:
        n_docs = len(corpus)
        n_features = len(self.vocabulary_)
        matrix = np.zeros((n_docs, n_features))

        for i, doc in enumerate(corpus):
            tokens = self._preprocess(doc)
            ngrams = self._get_ngrams(tokens)
            counts = Counter(ngrams)

            for ng, count in counts.items():
                if ng in self.vocabulary_:
                    idx = self.vocabulary_[ng]
                    matrix[i, idx] = count

        return matrix

    def fit_transform(self, corpus: List[str]) -> np.ndarray:
        self.fit(corpus)
        return self.transform(corpus)


# Text Similarity
def cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
    dot = np.dot(vec1, vec2)
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return dot / (norm1 * norm2)


def jaccard_similarity(set1: Set[str], set2: Set[str]) -> float:
    intersection = len(set1 & set2)
    union = len(set1 | set2)
    return intersection / union if union > 0 else 0.0


def levenshtein_distance(s1: str, s2: str) -> int:
    """Compute Levenshtein edit distance."""
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])

    return dp[m][n]


# Text Classification
class NaiveBayesClassifier:
    """Multinomial Naive Bayes for text classification."""

    def __init__(self, alpha: float = 1.0):
        self.alpha = alpha
        self.class_priors = {}
        self.feature_probs = {}
        self.classes = None
        self.vocabulary = None

    def fit(self, X: List[str], y: List[str]) -> 'NaiveBayesClassifier':
        self.classes = list(set(y))
        n_classes = len(self.classes)
        n_docs = len(y)

        # Class priors
        class_counts = Counter(y)
        for cls in self.classes:
            self.class_priors[cls] = class_counts[cls] / n_docs

        # Build vocabulary
        vocabulary = set()
        for doc in X:
            tokens = re.findall(r'\b\w+\b', doc.lower())
            vocabulary.update(tokens)

        # Feature probabilities with smoothing
        self.vocabulary = list(vocabulary)
        vocab_size = len(self.vocabulary)

        for cls in self.classes:
            cls_docs = [X[i] for i in range(len(y)) if y[i] == cls]
            all_tokens = []
            for doc in cls_docs:
                tokens = re.findall(r'\b\w+\b', doc.lower())
                all_tokens.extend(tokens)

            token_counts = Counter(all_tokens)
            total = sum(token_counts.values())

            self.feature_probs[cls] = {}
            for word in self.vocabulary:
                count = token_counts.get(word, 0)
                self.feature_probs[cls][word] = (count + self.alpha) / (total + self.alpha * len(vocabulary))

        return self

    def predict(self, X: List[str]) -> List[str]:
        predictions = []
        for doc in X:
            tokens = re.findall(r'\b\w+\b', doc.lower())
            scores = {}

            for cls in self.classes:
                log_prob = math.log(self.class_priors[cls])
                for token in tokens:
                    if token in self.vocabulary:
                        log_prob += math.log(self.feature_probs[cls].get(token, 1e-10))
                scores[cls] = log_prob

            predictions.append(max(scores, key=scores.get))

        return predictions

    def predict_proba(self, X: List[str]) -> List[Dict[str, float]]:
        results = []
        for doc in X:
            tokens = re.findall(r'\b\w+\b', doc.lower())
            scores = {}

            for cls in self.classes:
                log_prob = math.log(self.class_priors[cls])
                for token in tokens:
                    if token in self.vocabulary:
                        log_prob += math.log(self.feature_probs[cls].get(token, 1e-10))
                scores[cls] = log_prob

            # Convert to probabilities
            max_log = max(scores.values())
            probs = {cls: math.exp(score - max_log) for cls, score in scores.items()}
            total = sum(probs.values())
            probs = {cls: p/total for cls, p in probs.items()}
            results.append(probs)

        return results


# Demo functions
def demo_tokenizers():
    print("--- Tokenizers ---")

    text = "Hello, world! This is a test... Don't you think?"

    print(f"Original: {text}")
    print(f"Whitespace: {WhitespaceTokenizer().tokenize(text)}")
    print(f"Regex: {RegexTokenizer().tokenize(text)}")
    print(f"WordPunct: {WordPunctTokenizer().tokenize(text)}")


def demo_preprocessing():
    print("\n--- Text Preprocessing ---")

    text = "Hello, WORLD! This is a TEST... 123"
    print(f"Original: {text}")
    print(f"Lowercase: {lowercase(text)}")
    print(f"No punctuation: {remove_punctuation(text)}")
    print(f"No digits: {remove_digits(text)}")
    print(f"Normalized: {remove_whitespace(text)}")
    print(f"Stopwords removed: {remove_stopwords(text)}")
    print(f"Stemmed: {stem_porter('running')} {stem_porter('flies')} {stem_porter('happily')}")
    print(f"Lemmatized: {lemmatize_simple('running')} {lemmatize_simple('better')}")


def demo_pipeline():
    print("\n--- Tokenizer Pipeline ---")

    pipeline = TokenizerPipeline()
    pipeline.add(lowercase).add(remove_punctuation).add(remove_digits).add(remove_whitespace)

    text = "Hello, WORLD! This is TEST 123..."
    processed = pipeline.process(text)
    tokens = pipeline.tokenize(text)

    print(f"Original: {text}")
    print(f"Processed: {processed}")
    print(f"Tokens: {tokens}")


def demo_bpe():
    print("\n--- BPE Tokenizer ---")

    # Note: Full BPE is complex, showing concept
    tokenizer = BPETokenizer(vocab_size=100)
    print("BPE Tokenizer initialized (simplified)")


def demo_count_vectorizer():
    print("\n--- Count Vectorizer ---")

    corpus = [
        "the cat sat on the mat",
        "the dog sat on the log",
        "cats and dogs are friends"
    ]

    vectorizer = CountVectorizer(stop_words={"the", "on", "and", "are"})
    X = vectorizer.fit_transform(corpus)

    print(f"Vocabulary: {vectorizer.vocabulary_}")
    print(f"Matrix shape: {X.shape}")
    print(f"Matrix:\n{X}")


def demo_tfidf():
    print("\n--- TF-IDF Vectorizer ---")

    corpus = [
        "the cat sat on the mat",
        "the dog sat on the log",
        "cats and dogs are friends",
        "the cat and dog played together"
    ]

    vectorizer = TFIDFVectorizer(stop_words={"the", "on", "and", "are", "a", "an"})
    X = vectorizer.fit_transform(corpus)

    print(f"Vocabulary: {vectorizer.get_feature_names()}")
    print(f"IDF values: {vectorizer.idf_}")
    print(f"TF-IDF shape: {X.shape}")
    print(f"TF-IDF matrix:\n{X}")

    # Check feature names
    print(f"Features: {vectorizer.get_feature_names()}")


def demo_text_similarity():
    print("\n--- Text Similarity ---")

    doc1 = "the cat sat on the mat"
    doc2 = "the dog sat on the mat"
    doc3 = "the bird flew in the sky"

    vectorizer = TFIDFVectorizer(stop_words={"the", "on", "a", "an"})
    X = vectorizer.fit_transform([doc1, doc2, doc3])

    sim_12 = cosine_similarity(X[0], X[1])
    sim_13 = cosine_similarity(X[0], X[2])
    sim_23 = cosine_similarity(X[1], X[2])

    print(f"Similarity(doc1, doc2): {sim_12:.4f}")
    print(f"Similarity(doc1, doc3): {sim_13:.4f}")
    print(f"Similarity(doc2, doc3): {sim_23:.4f}")

    # Jaccard
    tokens1 = set(doc1.split())
    tokens2 = set(doc2.split())
    tokens3 = set(doc3.split())
    print(f"Jaccard(doc1, doc2): {jaccard_similarity(tokens1, tokens2):.4f}")
    print(f"Levenshtein(doc1, doc2): {levenshtein_distance(doc1, doc2)}")


def demo_text_classification():
    print("\n--- Text Classification (Naive Bayes) ---")

    # Training data
    train_texts = [
        "I love this movie", "great film", "amazing acting", "wonderful story",
        "I hate this movie", "terrible film", "bad acting", "boring story"
    ]
    train_labels = ["positive", "positive", "positive", "positive",
                    "negative", "negative", "negative", "negative"]

    # Test data
    test_texts = [
        "I love this film",
        "terrible story",
        "great acting"
    ]

    clf = NaiveBayesClassifier(alpha=1.0)
    clf.fit(train_texts, train_labels)

    predictions = clf.predict(train_texts)
    print(f"Train predictions: {predictions}")

    test_preds = clf.predict(test_texts)
    print(f"Test predictions: {test_preds}")

    probas = clf.predict_proba(test_texts)
    print(f"Probabilities: {probas}")


def demo_search_engine():
    print("\n--- Simple Search Engine ---")

    documents = {
        "doc1": "Python is a great programming language",
        "doc2": "Java is also a popular programming language",
        "doc3": "Python and Java are both object-oriented",
        "doc4": "Machine learning with Python is powerful",
        "doc5": "Deep learning uses neural networks"
    }

    # Index documents
    vectorizer = TFIDFVectorizer(stop_words={"is", "a", "the", "and", "are", "with", "in", "of"})
    doc_texts = list(documents.values())
    doc_ids = list(documents.keys())

    tfidf_matrix = vectorizer.fit_transform(doc_texts)

    # Search
    query = "Python programming"
    query_vec = vectorizer.transform([query])

    similarities = []
    for i in range(len(doc_texts)):
        sim = cosine_similarity(query_vec[0], tfidf_matrix[i])
        similarities.append((doc_ids[i], sim))

    similarities.sort(key=lambda x: -x[1])

    print(f"Query: '{query}'")
    for doc_id, score in similarities:
        print(f"  {doc_id}: {score:.4f}")


def demo_text_generation():
    print("\n--- Markov Chain Text Generation ---")

    def build_markov_chain(text: str, order: int = 2) -> Dict:
        """Build Markov chain from text."""
        words = text.lower().split()
        chain = defaultdict(Counter)

        for i in range(len(words) - order):
            state = tuple(words[i:i+order])
            next_word = words[i+order]
            chain[state][next_word] += 1

        return chain

    def generate_text(chain: Dict, length: int = 50, start: tuple = None) -> str:
        if start is None:
            start = random.choice(list(chain.keys()))

        words = list(start)
        current = start

        for _ in range(length):
            if current not in chain:
                break
            next_word = max(chain[current], key=chain[current].get)
            words.append(next_word)
            current = tuple(words[-2:])  # for order=2

        return " ".join(words)

    # Training text
    corpus = "the quick brown fox jumps over the lazy dog. the dog barks at the cat. the cat runs away."

    chain = build_markov_chain(corpus, order=2)
    generated = generate_text(chain, length=20)
    print(f"Generated: {generated}")


def demo_text_statistics():
    print("\n--- Text Statistics ---")

    text = """Python is a high-level programming language.
    Python is easy to learn. Python is powerful."""

    tokens = re.findall(r'\b\w+\b', text.lower())
    word_count = len(tokens)
    unique_words = len(set(tokens))
    char_count = len(text)
    sentence_count = len(re.split(r'[.!?]+', text))

    freq = Counter(tokens)
    print(f"Characters: {char_count}")
    print(f"Words: {word_count}")
    print(f"Unique words: {unique_words}")
    print(f"Sentences: {sentence_count}")
    print(f"Vocabulary richness: {unique_words/word_count:.2f}")
    print(f"Most common: {freq.most_common(5)}")


def main():
    print("=" * 60)
    print("NLP TOKENIZER AND TF-IDF FROM SCRATCH")
    print("=" * 60)

    demo_tokenizers()
    demo_preprocessing()
    demo_pipeline()
    demo_bpe()
    demo_count_vectorizer()
    demo_tfidf()
    demo_text_similarity()
    demo_text_classification()
    demo_search_engine()
    demo_text_generation()
    demo_text_statistics()

    # Interactive
    print("\n--- Interactive Mode ---")
    print("Try NLP (or press Enter to skip):")
    try:
        while True:
            print("\nCommands:")
            print("  tokenize text - tokenize text")
            print("  tfidf corpus - compute TF-IDF")
            print("  classify text - classify sentiment")
            print("  search query - search documents")
            print("  stats text - text statistics")
            print("  x - exit")
            cmd = input("> ").strip().split()

            if not cmd: continue
            if cmd[0] == 'tokenize':
                text = ' '.join(cmd[1:]) if len(cmd) > 1 else "Hello world!"
                print(f"Tokens: {RegexTokenizer().tokenize(text)}")
            elif cmd[0] == 'tfidf':
                corpus = ["the cat sat", "the dog ran", "cat and dog"]
                vec = TFIDFVectorizer()
                X = vec.fit_transform(corpus)
                print(f"Features: {vec.get_feature_names()}")
            elif cmd[0] == 'classify':
                clf = NaiveBayesClassifier()
                clf.fit(["I love this", "I hate this"], ["positive", "negative"])
                text = ' '.join(cmd[1:]) if len(cmd) > 1 else "I love it"
                print(f"Prediction: {clf.predict([text])}")
            elif cmd[0] == 'search':
                demo_search_engine()
            elif cmd[0] == 'stats':
                text = ' '.join(cmd[1:]) if len(cmd) > 1 else "Hello world! Python is great."
                demo_text_statistics()
            elif cmd[0] == 'x':
                break
    except (ValueError, KeyboardInterrupt, EOFError):
        print("\nSkipping interactive mode.")

    print("\n" + "=" * 60)
    print("Algorithm complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()