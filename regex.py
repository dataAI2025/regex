import re
from collections import Counter

paragraph = '''I love teaching. If you do not love teaching
what else can you love. I love Python if you do not love
something which can give you all the capabilities to develop
an application what else can you love.'''

# Nettoyage et séparation des mots
words = re.findall(r'\b\w+\b', paragraph.lower())
# Comptage des fréquences
word_counts = Counter(words)
print(word_counts)
# - 2.Extract these numbers from this whole text and find the distance between the two furthest particles.
txt = '''The position of some particles on the horizontal x-axis are -12, -4, -3 and -1 in
the negative direction, 0 at origin, 4 and 8 in the positive direction.The position of some particles on the horizontal x-axis are -12, -4, -3 and -1 in
the negative direction, 0 at origin, 4 and 8 in the positive direction.'''
match_position = re.findall(r'\d',txt)
print("Les points :",match_position)
Match_double_points = re.findall(r'-?\d+',txt)
print("sorted_points :", Match_double_points)
# Calculons la distance
#distance = Match_double_points[len(Match_double_points)-1] - Match_double_points[0]
first = Match_double_points[0]
last = Match_double_points[len(Match_double_points)-1]
distance = int(last) - int(first)
print("La distance est :",distance)
def is_valid_variable(name):
    pattern = r'^[a-zA-Z_]\w*$'
    return bool(re.match(pattern, name))

# Tests
print(is_valid_variable('first_name'))  
print(is_valid_variable('first-name'))   
print(is_valid_variable('1first_name'))  
print(is_valid_variable('firstname'))

# Exercises: Level 3
# 1. Clean the following text. After cleaning, count three most frequent words in the string.
sentence = '''%I $am@% a %tea@cher%, &and& I lo%#ve
%tea@ching%;. There $is nothing; &as& mo@re rewarding as
educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching
m%o@re interesting tha@n any other %jo@bs. %Do@es thi%s
mo@tivate yo@u to be a tea@cher!?'''
correct_sentence = re.sub(r'[^a-zA-Z\s]','',sentence)
print( "La bonne phrase :",correct_sentence)
# Nettoyage et séparation des mots
words_1 = re.findall(r'\b\w+\b', sentence.lower())
# Comptage des fréquences
word_counts_1 = Counter(words)
print(word_counts_1)