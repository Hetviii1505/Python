# Break unables a program to skip over a part of code. 
# Break statement terminates the very loop it lies within.
# Continue statement skips the rest of the loop statements and causes the next iteration to occur.
for i in range(12):
    if(i==10):
      # Break --> Loop ko chodkar nikal joa
        continue # skip the iteration
    
    print("5 x ",i+1,"= ",5*(i+1))


