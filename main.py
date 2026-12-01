text = input('Please enter a sentence of your choice: ').split()

count = 0

word_count = {}


longest_word = None
longest_words = []

for word in text:
    word = word.strip('!.,?').lower()
    word_length = len(word)

    if word:

        word_count[word] = word_count.get(word, 0) + 1

        count = count + 1


        if longest_word is None:
            longest_word = word
            longest_words = [word]

        elif word_length > len(longest_word):
            longest_word = word
            longest_words = [word]

        elif word_length == len(longest_word) and word not in longest_words:
            longest_words.append(word)


unique_words = len(word_count)

if count > 0:
    ttr = unique_words / count

else:
    ttr = 'N/A'


print('Total words:',count)
print('Longest words:',longest_words)
print('Unique words:',unique_words)
print('TTR:',ttr)
print(word_count)
