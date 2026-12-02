import re

def summarize_text(text, num_sentences=2):
    sentences = [s.strip() for s in text.split('.') if len(s.strip()) > 0]
    words = re.findall(r'\w+', text.lower())
    
    stop_words = {
        "the", "is", "in", "and", "to", "of", "a", "for", "on", 
        "with", "as", "by", "at", "an", "be", "this", "that", "it"
    }
    
    word_frequencies = {}
    for word in words:
        if word not in stop_words and len(word) > 2:
            word_frequencies[word] = word_frequencies.get(word, 0) + 1

    sentence_scores = {}
    for sentence in sentences:
        for word in re.findall(r'\w+', sentence.lower()):
            if word in word_frequencies:
                sentence_scores[sentence] = sentence_scores.get(sentence, 0) + word_frequencies[word]

    top_sentences = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:num_sentences]
    summary = ". ".join([s for s in sentences if s in top_sentences]) + "."
    
    return summary

article = """
Artificial intelligence is a branch of computer science that aims to build smart machines. 
These systems are capable of performing tasks that typically require human intelligence. 
Today, companies around the world rely heavily on artificial intelligence for automation and data analysis. 
Learning to code and building real projects from scratch is the best way to enter this field. 
Successful developers focus on understanding algorithms rather than copying ready-made code.
"""

print("--- Generated Summary ---")
print(summarize_text(article, num_sentences=2))
