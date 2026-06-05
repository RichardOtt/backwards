def reverse_words(line):
    return ' '.join(reversed(line.split(" ")))

line = input("Please enter something to reverse:\n")
backwards = reverse_words(line)
print(backwards)