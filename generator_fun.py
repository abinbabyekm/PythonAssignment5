def even_numbers():

    for i in range(2,100):
        if i%2==0:
            yield i


for i in  even_numbers():
     print(i)    
