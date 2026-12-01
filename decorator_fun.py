def main(x):

    def sub():
        print("Hello ")
        x()
    return sub


@main
def xyz():

    print("My name is Abin ")

xyz()    
