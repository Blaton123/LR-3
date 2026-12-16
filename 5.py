lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)
word_stats = {}

for line in lines:
    for word in line.split():
        word = word.strip('.,!?;:"()[]«»—-').lower()        
        if word:  
            if word in word_stats:
                word_stats[word] += 1
            else:
                word_stats[word] = 1
print(f"Статистика слов: {word_stats}")
