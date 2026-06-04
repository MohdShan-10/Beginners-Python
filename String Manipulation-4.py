words = (input('Enter a sentence ==> ').lower()).split()
alpha = 'abcdefghijklmnopqrstuvwxyz'
for i in alpha:
    for word in words:
        if word.startswith(i):
            print(word)