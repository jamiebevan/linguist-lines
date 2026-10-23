text = input('Please enter a sentence of your choice: ').split()

count = 0


longest_word = None

for word in text:
    word = word.strip('!.,?')
    word_length = len(word)
    if word:

        count = count + 1

        if longest_word is None:
            longest_word = word

        elif word_length > len(longest_word):
            longest_word = word


print('Total words:',count)

print('Longest word:',longest_word)
