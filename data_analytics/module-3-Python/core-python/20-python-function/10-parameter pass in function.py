# parameter is also called arguments 
# A parameter always pass in function
# A parameter is single and multiple 


# single parameter
# def Name(fnm):
#     return fnm 
# print("Your firstName is :",Name("Brijesh"))

# multiple parameter
def Name(fnm,lnm,age,pin):
    firstName="my firstname is :"+fnm + "\n"
    lastName="my lastname is :"+lnm + "\n"
    age="my age is :"+age + "\n"
    pin="my pinocode  is :"+pin + "\n"
    print(firstName,lastName,age,pin)
Name("Brijesh","pandey","35","360005")