with open(r"C:\100 days python code\day 31-60\data.txt", "r") as data:  
    text=data.read()

#split the text into words
words=text.split()
print(words)

word_count={}

for word in words:
    word=word.strip(".,!?").lower()

    if word in word_count:
        word_count[word]+=1
    else:
        word_count[word]=1

#open the output file for writing
with open("word_count.txt","w") as output:
    for word,count in word_count.items():
        output.write(f'{word}:{count}')