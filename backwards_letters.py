def reverse_letters(line):
    return ''.join(reversed(line))

line = input("Please enter something to reverse:\n")
backwards = reverse_letters(line)
print(backwards)