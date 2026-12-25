a = input("enter your name:");
print("hello",a,"!");#here we used "" for string msg and then a for printing variable value

#b =input("enter your age:",a); if you type like this output would never be eneter your age : aryan
# to get the output like this we use variable in parenthesis {} and mention f before double quotes.

b=input(f"enter your age {a}:");
print(a,"is",b,"years old");

#alternative way to print same can be using nested quotes with +variable+
c=input("enter your age "+a+":");
print(a,"is",c,"years old");