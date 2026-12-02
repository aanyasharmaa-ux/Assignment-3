#**OUESTION2**Identify the bug in the following code : price="100$";print('Price is"+price.replace("$"," ")). What is the resulting output
price="100$"
print("Price is "+price.replace("$"," "))
print(len(price.replace("$"," ")))
#CORRECTED CODE:
price="100$"
print("Price is "+price.replace("$",""))
print(len(price.replace("$","")))


#**OUESTION 3**Given a string data="apple:banana:cherry".write a single line of code to convert this into list of fruits using the appropriate string method.
data="apple:banana:cherry"
print(data.split(":"))