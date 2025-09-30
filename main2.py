class flashc:
    def __init__(self,word,meaning):
        self.word = word
        self.meaning = meaning

    def __str__(self):
        return self.word + "("+ self.meaning + ")"
    
flash = []
while True:
    word = input("enter a word: ")
    meaning = input("Enter the meaning: ")

    flash.append(flashc(word,meaning))
    ch = input ("enter do you want to continue (y/n)")
    if ch.lower() == "n":
        break
    print("The flash cards are")
    for i in flash
    print (">", i )