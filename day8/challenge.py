def calculate_love_score(name1, name2):
    name_list = name1 + name2

    true_words = "true"
    love_words = "love"
    
    true_words_count = []
    love_words_count = []
    
    for i in true_words:
        true_words_count.append(name_list.count(i))


    for i in love_words:
        love_words_count.append(name_list.count(i))

    true_total = 0
    for i in true_words_count:
        true_total +=i 

    love_total = 0
    for i in love_words_count:
        love_total += i

    print(f"{str(true_total) + str(love_total)}")

calculate_love_score("Angela Yu", "Jack Bauer")