# import re
# text='tops technologies provides training in DS , DA and all software programmes'
# match or search with regEx
# match=re.search(r"technologies",text)
# print(match) 

# match=re.search(r"infotech",text)
# print(match) 

# exceptions handling 
# try:
#     import re
#     text='tops technologies provides training in DS , DA and all software programmes'
#     match=re.search(r"technologies provides",text)
#     print(match) 
# except Exception as e:
#     print("Something went wrong may be not matched pattern",e)


# if match not found 
# import re
# text='tops technologies provides training in DS , DA and all software programmes'
# # match or search with regEx
# match=re.search(r"infotech",text)

# if match:
#     print("Match found",match.group())
# else:
#     print("Match not found")
 
 
# re module : used for regEx 

# import re 
# text="There are 38 students in class are present and 12 students are absent out of 50 students"
# # pattern=r"\d+"  # This pattern is match one or more digits
# res=re.findall(r"\d+",text)
# print(res)


import re 
# text="python3 is a programming language"
# res=re.findall(r"[A-Z]",text)
# print(res)

# text="Python3 is a programming Language"
# res=re.findall(r"[A-Z]",text)
# print(res)

# text="Python3 is a programming Language"
# res=re.findall(r"[a-z]",text)
# print(res)


# import re 
# text="Order Numbers is : 45878"
# match=re.search(r"\d+",text)

# print("matched all data is :",match.group())
# print("start data :",match.start())
# print("matched end data :",match.end())
# print("matched Span :",match.span())


# IGNORECASE is a flag data
import re 
# without ignore
text="Python is a Programming Language"
res=re.findall(r"python",text)
print(res)

text="Python is a Programming Language"
res=re.findall(r"python",text, re.IGNORECASE)
print(res)