# Santa needs the items in his list quantified. His list is stored as code, and he needs the difference between the code representation of string literal and in-memory
import re as regex
original_string = []
original_code =[]
original_encode = []
with open("D:\\Documents\\CodingandProg\\py\\day8input.txt") as input:
    for line in input:
        revised_string = regex.sub("\n","",line) # remove new line breaks
        original_string = original_string + [revised_string] # create list of the original string
        code_string = regex.sub(r'^\"|\"(?!.*\")',"",revised_string) # replace first and last " and new lines with nothing.
        code_string = regex.sub(r'\\[x][\da-f][\da-f]|\\\\|\\\"',"z",code_string) # Use regex to replace a \x followed by two hexadecimal characters, an escape \ (\\), or a " (\") in a new string for the code memory
        original_code = original_code + [code_string]
        encode_string = regex.sub(r'\\[x][\da-f][\da-f]',"zzzzz",revised_string)
        encode_string = regex.sub(r'\\\"|\\\\',r'zzzz',encode_string)
        encode_string = regex.sub(r'\"',"zzz",encode_string)
        original_encode = original_encode + [encode_string]
original_string = ''.join(original_string) # convert list to string
original_code = ''.join(original_code)
original_encode = ''.join(original_encode)
print(len(original_string) - len(original_code))
print(len(original_encode)-len(original_string))