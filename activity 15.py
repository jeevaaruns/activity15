'''try:
    age=int(input('enter your age: '))
    if age<18:
        raise  ValueError
    else:
        print('age is valid')
except ValueError:
    print('age is invalid')

try:
    num1=int(input('num1= '))
    num2=int(input('num2= '))
    result=num1/num2
    print('result= ',result)

except ZeroDivisionError:
    print('the answer is undefined')

except SyntaxError:
    print('you have done a syntax error')

except:
    print('invalid input')

finally:
    print('the code will be excecuted as your wish')'''


valid=False
while not valid:
    try:
        n=int(input('num: '))

        while n%2==0:
            print('n is divisible by 2')
        valid=True
    except ValueError:

        print('input invalid')