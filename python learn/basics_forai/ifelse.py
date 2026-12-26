#a=input("enter number:"); HERE INPUT IS STORED AS STRING SO WE NEED TO CONVERT IT INTO INTEGER USING int() FUNCTION
a=int(input("enter number:"));
if a == 2: 
   print("number is smallest even number");
   
elif a == 0:  
 print("number is neither even nor odd");
else:
  print("number is not smallest even number");
