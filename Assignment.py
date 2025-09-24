#Assignment
num=int(input("Enter a number: "))
#to find if no is even or odd
def even_odd():
    '''idk'''
    if num%2==0:
        print('your num',num,'is even' )
    else:
        print('your num',num,'is odd')

#to find if no is positive or negative
def positive_negative():
    '''idk'''
    if num>=0:
        print('your num',num,'is positive')  
    else:
        print('your num',num,'is negative')

#to find square of a number
def square():
    '''idk'''
    print('the square of your num',num,'is',num**2)

#to find cube of a number
def cube():
    '''idk'''
    print('the cube of your num',num,'is',num**3)

def main():
    even_odd()
    positive_negative()
    square()
    cube()

main()