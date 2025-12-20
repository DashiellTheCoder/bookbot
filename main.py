from stats import get_num_words, letter_count, sort_on, listCount
import sys

def get_boot_text(filepath):
    with open(filepath) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    bookpath = sys.argv[1]
    fileString = get_boot_text(bookpath)
    totalWords = get_num_words(fileString)

    wordDict = letter_count(totalWords)
    letters = listCount(wordDict)
    letters.sort(reverse=True,key=sort_on)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at books/{bookpath}...")
    print("----------- Word Count ----------")
    print(f"Found {len(totalWords)} total words")
    print("--------- Character Count -------")
    for item in letters:
        print(f"{item['char']}: {item['num']}")
    
    print("============= END ===============") 

    print(sys.argv)
main()