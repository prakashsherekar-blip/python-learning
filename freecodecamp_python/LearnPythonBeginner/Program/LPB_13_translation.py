

def translate(phrase):
    translation  = ''
    for letters in phrase:
        if letters.lower() in 'aieou':
            if letters.upper():
                translation = translation + 'G'
            else:
                translation = translation + 'g'
        else:
            translation = translation + letters
    return translation

print(translate(input('Enter the phrase: ')))