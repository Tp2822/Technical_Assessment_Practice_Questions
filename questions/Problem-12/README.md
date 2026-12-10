Challenge 14: Anagram Grouper

You're building a word puzzle helper.

Step 1: Are They Anagrams?

is_anagram(word1, word2) returns whether two words are anagrams of each other (same letters, any order), case-insensitive, ignoring spaces.

python
is_anagram("listen", "silent")      # True
is_anagram("Dormitory", "dirty room")  # True
is_anagram("hello", "world")        # False



Step 2: Group Anagrams

group_anagrams(words) groups a list of words into sublists of anagrams of each other.

python
group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
# [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]


Step 3: Largest Group

largest_anagram_group(words) returns the biggest group. If there's a tie, return the one whose first word appears earliest in the input.

python
largest_anagram_group(["eat", "tea", "tan", "ate", "nat", "bat"])
# ["eat", "tea", "ate"]
Step 4: Find the Odd One Out

odd_one_out(words) returns the single word that has no anagram partner in the list, assuming exactly one exists.

python
odd_one_out(["eat", "tea", "bat"])  # "bat"

Things to think about: empty list, a list where every word is its own group, duplicate words in the input (is "eat" appearing twice its own anagram group with itself?), case and spacing.