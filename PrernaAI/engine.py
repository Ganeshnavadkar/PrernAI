# Tokenizer component of the PrernaAI engine
class Tokenizer:
# Convert a sentence into individual words
    def tokenize(self, text):
# Convert text to lowercase and seprate words
        words = text.split()
# Return the list of the words
        return words