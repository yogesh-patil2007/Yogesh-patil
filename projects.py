# message  = input("enter the code:")
# words = message.split()
# import random
# letters = "abcdefghijklmnopqrstuvwxyz"
#                                                                                    # print(words)
# for word in words:
#    if len(word) < 3:
#       print(word[::-1])
#    elif len(word) >= 3:
#     hello =  (word[1:] + word[0])
#     for i in range(3):
#      random_char = random.choice(letters)
#      byy = random_char + hello 
#      print (byy)
prefer = input("what you want to do code/decode: ")

import random
if prefer=="code":
  message = input("enter the code:")
  words = message.split()
  letters = "abcdefghijklmnopqrstuvwxyz"
  for word in words:
    if len(word) < 3:
        print(word[::-1])

    elif len(word) >= 3:
        hello = word[1:] + word[0]

        for i in range(3):
            random_char = random.choice(letters)
            hello = random_char + hello

        for i in range(3):
          random_char = random.choice(letters)
          hello = hello + random_char
        
                
            
            
    
    print(hello,end=" ")


elif prefer=="decode":
   output = input("enter the output:")
   decode = output.split()
   for word in decode:
     if len(word)<3:
        new = word[-1] + word[:-1]
     elif len(word)>= 3:
        new =word[-4] + word[3:-4]
        print(new,end=" ") 

else:
   print("invalid requirement")        

          