"""
use pure probability to deal with uncertain data
No Deep learning here, No learning, No BackProb.
Just Math.
"""

# training data 
emails = [
    ("free money now", "spam"), 
    ("free offer click", "spam"), 
    ("meet me now", "ham"), 
    ("lets meet for lunch", "ham"), 
    ("click meet for lunch", "spam"), 
    ("click here for free prize", "spam"), 
    ("lunch tomorrow", "ham")
]

def train (emails): 
    spam_cnt = 0 
    # spam -1, ham +1
    spam_word_counts= {}
    ham_word_counts= {}
    all_words = set()
    for i in emails: 
        if(i[1] == 'spam'): spam_cnt += 1
        words = i[0].split(" ") 
        if(i[1] == 'spam'):  
            for j in words:
                all_words.add(j)
                spam_word_counts[j] = spam_word_counts.get(j, 0) + 1
        else: 
            for j in words: 
                all_words.add(j)
                ham_word_counts[j] = ham_word_counts.get(j,0) + 1

    total_unique_words = len(all_words)
    ham_cnt = len(emails) - spam_cnt
    spam_words_prob = {}
    ham_words_prob= {}
    spam_prob = spam_cnt / len(emails)
    ham_prob = ham_cnt / len(emails)
    for k,v in spam_word_counts.items(): 
        spam_words_prob[k] = (v+1)/(spam_cnt+total_unique_words)  
    for k,v in ham_word_counts.items(): 
        ham_words_prob[k] = (v+1)/(ham_cnt+total_unique_words) 
    return spam_prob, ham_prob, spam_words_prob, ham_words_prob, spam_cnt, total_unique_words, ham_cnt

def predict (email, param): 
    spam_prob = param[0] 
    ham_prob = param[1] 
    spam_words_prob = param[2] 
    ham_words_prob= param[3] 
    spam_cnt = param[4]
    total_unique_words = param[5]
    ham_cnt = param[6]


    words = email.split(" ") 
    tot_spam_a_word = 1
    tot_ham_a_word = 1
    for i in words: 
        if i in spam_words_prob: 
            tot_spam_a_word *= spam_words_prob[i]
            if i not in ham_words_prob: 
                tot_ham_a_word *= 1 / (spam_cnt + total_unique_words)
        if i in ham_words_prob: 
            tot_ham_a_word *= ham_words_prob[i]
            if i not in spam_words_prob: 
                tot_spam_a_word *= 1 / (ham_cnt + total_unique_words)
    spam_a_word = tot_spam_a_word * spam_prob
    ham_a_word = tot_ham_a_word * ham_prob
    if spam_a_word > ham_a_word: 
        return 'spam'
    else: 
        return 'ham'

param = train(emails) 
print(predict('free lunch free', param ))
print(predict('lets meet tomorrow', param))
print(predict('click free offer', param))