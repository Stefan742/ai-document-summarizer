from utils import read_file
from summarizer import clean_text, summarize_text

path = input("Enter path to README or text file: ")

text = read_file(path)
cleaned = clean_text(text)
summary = summarize_text(cleaned)

print("\n--- SUMMARY ---\n")
print(summary)
