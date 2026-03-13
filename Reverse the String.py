#Reverse the string

def rev_text(text):
    reversed_text = ""
    for char in text:
        reversed_text = char + reversed_text
    return reversed_text
text = input("Enter text: ")
print("Reversed Text: ",rev_text(text))

# Under the logic (reversed_text = char + reversed_text)