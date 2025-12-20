
def get_num_words(bookText) :
    return bookText.split()

def letter_count(bookWords):
    letterDict = {}
    for word in bookWords:
        for letter in word:
            if letter.isalpha():
                letter = letter.lower()
                letterDict[letter] = letterDict.get(letter,0) +1
    return letterDict

def sort_on(items):
    return items["num"]

def listCount(letterDict):
    charList = []
    for key,value in letterDict.items():
        charList.append({"char": key, "num": value})
    return charList


