import random
import csv
file = open("trainingdata.csv","a")
words = input("Enter dataset of words: ")
wordsList = words.split(" ")
print("debug",wordsList)
#make pairs of words
curPair = []
wordPairs = []
for i in range(len(wordsList)-1):
    curPair = [wordsList[i], wordsList[i+1]]
    wordPairs.append(curPair)
    print("debug",curPair)
#now all pairs exist
#training data to use:apple banana hello orange apple banana sunshine orange hello apple banana morning orange apple hello banana orange sunshine apple banana hello orange apple morning banana hello orange apple banana sunshine hello orange apple banana morning hello apple orange banana sunshine apple hello orange banana apple banana hello orange    
#now generate all pair representations in format[[item1,item2],freq]
data = []
completedEntries = []
curCount = 0
for pair in wordPairs:
    if not (pair in completedEntries):
        for p in wordPairs:
            if p == pair:
                curCount += 1
        
        data.append([pair,curCount])
    curCount = 0
    completedEntries.append(pair)
print(data)
#now store training data to file

writer = csv.writer(file)
for entry in data:
    word1 = entry[0][0]
    word2 = entry[0][1]
    frequency = entry[1]
    writer.writerow([word1,word2,frequency])

file.close()

#now erase data from data list and replace with new training data file:
file = open("trainingdata.csv","r")
reader = csv.reader(file)
data = []
for row in reader:
    tempEntry = [[row[0],row[1]],int(row[2])]
    data.append(tempEntry)
file.close()
#now needs prompt word and generate from there:
numWords = int(input("Enter num of words to generate: "))
promptWord = input("Enter prompt word: ")
curWord = promptWord

for i in range(numWords):#assuming 5 items
    candidates = []
    weights = []
    for entry in data:
        if entry[0][0] == curWord:
            candidates.append(str(entry[0][1]))
            weights.append(entry[1])

    #print(candidates)
    #print("-------------------------------------")
    #print(weights)
    #print("----------------------------------------")
    curWord = random.choices(candidates,weights)[0]
    print(curWord)
