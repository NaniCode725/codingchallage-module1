def reverse_string(text):
    return text[::-1]
print(reverse_string('lovely'))
print(reverse_string('Python'))

def reverse_string_clean (text):
    clean_text = "".join(char for char in text if char.isalnum())
print(reverse_string_clean("Hello, World!"))

# palindrome 
def is_palindrome(text):
    clean_text =  "".join(char.lower() for char in text if char.isalnum())
    return clean_text == clean_text[::-1]
print(is_palindrome('racecar'))


    



