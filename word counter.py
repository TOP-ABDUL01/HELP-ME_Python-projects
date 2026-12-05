# Build a word counter.
# Input: I love learning Python
# Output: 4 words


words = input('Input: ')
word_list = words.split(' ')
count = 0
for _ in word_list:
    count += 1

print('Output:', count, 'words')

