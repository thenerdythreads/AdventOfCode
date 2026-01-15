# Find the naughty and nice strings
# nice: contains at least 3 vowels (excluding y), at least one letter twice in a row (aa,bb,cc,etc), and does not contain ab, cd, pq, or xy
import re as regex
original_list = []
def double_letters(word): # define a function named double_letters that takes a single string parameter and test a boolean
    for letter in range(len(word)-1): #stop at the second to last letter to avoid error
        if word[letter]==word[letter+1]: # If the letter matches the letter in the next indexed position, return true
            return True
    return False
def excluded_characters(characters,string):
    for pair in characters:
        if pair in string: # Look for the items from an array in the string over iteration
            return True
    return False
def included_characters(characters,string,original_string):
    for character in characters: # for the list of characters
        result = regex.sub(character,"",string) # remove the character from the string
        string = result #feed the new string into the regex-ed result
        if len(string) <= len(original_string) - 3: # If the end result length is LESS THAN or equal to three letters shorter, return True
            return True
    return False
excluded = ["ab","cd","pq","xy"] # list of excluded pairs
included = ["a","e","i","o","u"] # list of counted letters
with open("D:\\Documents\\CodingandProg\\py\\day5input.txt") as input:
    for line in input:
        line = line.replace("\n","") # Clear new line characters
        if included_characters(included,line,line) and double_letters(line) and excluded_characters(excluded,line) == False: # if there are three vowels and at least one set of double letters and there are none of the prohibited combos, add the line to the list of approved strings
            original_list=original_list+[line]
print(len(original_list))
# Now nice contains a pair of any two letters that appear twice in the string without overlapping, and contains at least one letter that repeats with exactly one letter between them
def triple_letters(string): # define a function named triple letters that takes a single string parameter and test a boolean
    for letter in range(len(string)-2): #stop at the second to last letter to avoid error
        if string[letter]==string[letter+2]: # If the letter matches the letter two indexed positions over, return true
            return True
    return False
def excluded_array(string):
    for letter in range(len(string)-1):
        pair = string[letter] + string[letter+1]
        if pair in string[letter+2:]:
            return True
    return False
original_list = []
with open("D:\\Documents\\CodingandProg\\py\\day5input.txt") as input:
    for line in input:
        line = line.replace("\n","")
        if triple_letters(line) and excluded_array(line):
            original_list = original_list + [line]
print(len(original_list))