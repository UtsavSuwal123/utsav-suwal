#Storing String
"""
my_name="Utsav suwal"
print(f"{my_name}")

text1="I'm learning Python"
print(f"{text1}")

text2='Ram said,"I\'ve a pen "'
print(f"{text2}")

multiline='''Dear Manager,
I am on leave!
Thanks'''
print(f"{multiline}")

special_char="\\n and \\t are special character. We use \\\\ to escape"
print(f"{special_char}") 

"""


#Indexing and slicing

'''  
my_str="We are learning Python and it's fun!"
print(f"{my_str[0]}")
print(f"{my_str[8]}")
print(f"{my_str[-1]}")
print(f"{my_str[16:22]}")
print(f"{my_str[-4:-1]}")
print(f"{my_str[7:15:3]}")
print(f"{my_str[::-1]}")
print(f"{my_str[5:]}")
print(f"{my_str[:11]}") 
 '''

#Generic functions
''' str_1="Hello"
str_2="World"
print(str_1+str_2)
greetings=str_1+" "+str_2
print(greetings)
my_str=str_1*3
print(my_str)
print(len(my_str))
greetings_upper=greetings.upper()
print(greetings_upper)
greetings_lower=greetings.lower()
print(greetings_lower)
greetings_title=greetings.title()
print(greetings_title)
greetings_swap=greetings.swapcase()
print(greetings_swap) '''


#data check functions
""" str_1='Hello'
str_2='134'
str_3='##abc123##'
str_4=''
print(str_1.isalpha())
print(str_1.isdigit())
print(str_2.isalnum())
print(str_4.isspace())
print(str_3.startswith("abc"))
print(str_3.endswith("3"))
print(str_1.startswith("He") and str_1.endswith("lo"))
print(str_3.strip("#"))
print(str_3.lstrip("#"))
 """
#Data Manipulation functions
""" file_name="report_2026.pdf"
cut=file_name.split(".")
print("file_name:",cut[0])
print("extension:",cut[1]) """

""" my_date="2026-03-05"
cut=my_date.split("-")
print(cut) """

""" my_str="PYTHON"
add=".".join(my_str)
print(add) """

""" laptop_names=['Dell','HP','Mac']
to_join="-".join(laptop_names)
print(to_join)
 """
""" 
str_1 =" Hello, World!"
to_replace=str_1.replace("World","Python")
print(to_replace) """

""" str_2 =" 2026-03-01.csv"
to_replace=str_2.replace("-","/")
print(to_replace)
 """

"""  str_2 =" 2026-03-01.csv"
to_replace=str_2.replace("-","/")
print(to_replace)
 """
""" str_3 ="Pineapple"
for_index=str_3.index("apple")
print(for_index) """


""" my_name="Utsav Suwal"
count_vowel=my_name.count("a")+my_name.count("e")+my_name.count("i")+my_name.count("o")+my_name.count("u")+my_name.count("A")+my_name.count("E")+my_name.count("I")+my_name.count("O")+my_name.count("U")
print(count_vowel) """

""" my_name="Utsav Suwal"
vow=0
for i in my_name:
    if i in "aeiouAEIOU":
        vow=vow+1
print(vow)
 """


""" my_str="Hello, World!"
count_occur=my_str.count('l')
print(count_occur) """


