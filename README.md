📝 Extractive Text Summarizer (Pure Python)

A clean, zero-dependency Python tool that performs extractive text summarization using word frequency analysis and sentence scoring. It identifies and extracts the most informative sentences from a given text while preserving their original chronological order.

🚀 Key Features

Zero External Dependencies: Built entirely using Python's standard re (Regular Expressions) module—no pip install or heavy NLP libraries required.

Stopword & Short-Word Filtering: Automatically ignores common English stopwords (e.g., "the", "and", "is") and words with 2 or fewer characters to ensure accurate keyword weighting.

Chronological Summary Ordering: Ranks sentences by relevance score but reconstructs the final summary in the exact order the sentences appeared in the original text.

Customizable Output Length: Easily control the exact number of sentences returned via the num_sentences parameter.

🛠️ Requirements

Python 3.x (No external packages needed).

💻 Usage

Save the script as summarizer.py.

Run the script directly from your terminal:

python summarizer.py


Code Example

from summarizer import summarize_text

article = """
Artificial intelligence is a branch of computer science that aims to build smart machines. 
These systems are capable of performing tasks that typically require human intelligence. 
Today, companies around the world rely heavily on artificial intelligence for automation and data analysis. 
Learning to code and building real projects from scratch is the best way to enter this field. 
Successful developers focus on understanding algorithms rather than copying ready-made code.
"""

print("--- Generated Summary ---")
print(summarize_text(article, num_sentences=2))


Example Output

--- Generated Summary ---
Artificial intelligence is a branch of computer science that aims to build smart machines. Today, companies around the world rely heavily on artificial intelligence for automation and data analysis.


⚙️ How It Works

Sentence & Word Tokenization: Splits the input text into sentences using periods (.) and extracts lowercase alphanumeric tokens using re.findall(r'\w+', text.lower()).

Frequency Calculation: Counts occurrences of meaningful words (ignoring stopwords and tokens with length $\le 2$).

Sentence Scoring: Calculates a score for each sentence by summing the frequency weights of its constituent keywords.

Selection & Reconstruction: Selects the top $N$ (num_sentences) highest-scoring sentences and joins them back together in their original order.

📄 License

This project is open-source and free to use for learning and personal projects.
