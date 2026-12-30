# Program 107: NLP Tokenizer and TF-IDF from Scratch

## Problem
Implement text tokenization, vocabulary building, TF-IDF vectorization, and text preprocessing from scratch.

## Approach
**Tokenization**: Split text into tokens (whitespace, regex, word-punct, BPE)
**TF-IDF**: Term Frequency-Inverse Document Frequency vectorization
**Text Classification**: Naive Bayes for sentiment analysis
**Text Similarity**: Cosine similarity, Jaccard, Levenshtein distance
**Search Engine**: TF-IDF based document retrieval

## How to Run
```bash
python 11-data-science/107-nlp-tokenizer-tfidf/main.py
```

## Sample Output
```
=== NLP TOKENIZER AND TF-IDF FROM SCRATCH ===

--- Tokenizers ---
Original: Hello, world! This is a test... Don't you think?
Whitespace: ['Hello,', 'world!', 'This', 'is', 'a', 'test...', "Don't", 'you', 'think?']
Regex: ['hello', 'world', 'this', 'is', 'a', 'test', 'don', 't', 'you', 'think']
```

## Try It Yourself
1. Implement WordPiece tokenizer
2. Add subword tokenization (SentencePiece)
3. Implement contextual embeddings (ELMo/BERT-style)
4. Add sequence labeling (NER, POS tagging)