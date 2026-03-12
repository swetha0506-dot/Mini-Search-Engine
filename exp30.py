import os
import re
from collections import defaultdict, Counter

class MiniSearchEngine:

    def __init__(self):
        self.index = defaultdict(dict)
        self.documents = {}

    def tokenize(self, text):
        return re.findall(r'\w+', text.lower())

    def index_files(self, folder):

        for file in os.listdir(folder):

            if file.endswith(".txt"):

                path = os.path.join(folder, file)

                with open(path, "r", encoding="utf-8") as f:
                    text = f.read()

                words = self.tokenize(text)

                self.documents[file] = text

                counts = Counter(words)

                for word, freq in counts.items():
                    self.index[word][file] = freq

        print("Indexing completed.")

    def keyword_search(self, word):

        word = word.lower()

        if word not in self.index:
            print("No results found.")
            return

        results = self.index[word]

        ranked = sorted(results.items(), key=lambda x: x[1], reverse=True)

        print("\nKeyword Search Results:\n")

        for doc, score in ranked:
            print(f"{doc} (score={score})")

    def phrase_search(self, phrase):

        phrase = phrase.lower()

        print("\nPhrase Search Results:\n")

        found = False

        for doc, text in self.documents.items():

            if phrase in text.lower():
                print(doc)
                found = True

        if not found:
            print("No phrase match found.")


engine = MiniSearchEngine()

folder = "documents"

engine.index_files(folder)

while True:

    print("\n1 Keyword Search")
    print("2 Phrase Search")
    print("3 Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        word = input("Enter keyword: ")
        engine.keyword_search(word)

    elif choice == "2":

        phrase = input("Enter phrase: ")
        engine.phrase_search(phrase)

    elif choice == "3":
        break