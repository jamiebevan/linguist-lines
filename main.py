text = input('Please enter a sentence of your choice: ').split()

count = 0


longest_word = None
longest_words = []

for word in text:
    word = word.strip('!.,?')
    word_length = len(word)

    if word:

        count = count + 1


        if longest_word is None:
            longest_word = word
            longest_words = [word]

        elif word_length > len(longest_word):
            longest_word = word
            longest_words = [word]

        elif word_length == len(longest_word):
            longest_words.append(word)



print('Total words:',count)

print('Longest words:',longest_words)

