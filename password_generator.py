import random
import string

# Ask the user what kind of password they want
the_answer = input('Do you need a weak password or a strong one?').lower()

# Generate 5 random lowercase words (each 6 letters long)
words = [''.join(random.choice(string.ascii_lowercase) for _ in range(6)) for _ in range (5)]

# Generate password based on user choice
if the_answer == 'weak':
    # Choose 2 random words and join them with a space 
    the_password = ' '.join(random.sample(words, 2))

elif the_answer == 'strong':
    # Generate a random mix of letters, numbers, and symbols
    the_password = ''.join(random.choice(string.ascii_letters + string.digits + string.punctuation) for _ in range(13))

else:
    the_password = None
    print("Invalid answer! Please select 'weak' or 'strong'")

# Display the password only if it was generated
if the_password:    
    print(f'the generated password: {the_password}')
