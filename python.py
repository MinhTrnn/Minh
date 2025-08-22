import random
from functools import partial
#1. Viết một hàm generator sinh ra các số hoàn hảo nhỏ hơn n.
    # (Số hoàn hảo là số mà tổng các ước số thực sự của nó bằng chính nó, ví dụ: 6 = 1 + 2 + 3).

def generator(n):
    sum = 0
    for i in range(1,n):
        if n % i == 0:
            yield i
            sum += i
    
    if sum == n:
        print('true')
    else:
        print('false')



#2. check ERROR status in log.txt by line

def read_log():
    with open("log.txt", "r", encoding="utf-8") as log:
        for line in log:
            if "ERROR" in line:
                yield line.strip()

# arguments với dấu * hiển thị các arguments dưới dạng, ** json 

def show_args(*gia_tri): 
    print(gia_tri)

def show_kargs(**gia_tri):
    print(gia_tri)


def show_all(*args, **kargs):
    print('*args:',args)
    print('*kargs:',kargs)

# các tham số sau dấu * luôn bắt buộc truyền theo cú pháp key=value, có thể gán 1 value mặc định cho 1 key

def introduce(name:str,*,age:str,pos:str) -> str:
    print(name,age,pos)

# kết hợp nhiều loại tham số trong một function  def combined_parameters(positional-only, /, positional-or-keyword, *, keyword-only):
def combine(a,b,/,c,d,*,e,f=10):
    print(a,b,c,d,e,f)




# dùng '/' để sắp xếp các biến theo thứ tự

def count(a:int, b: int, /,solution: str) -> int | str:
    if solution == 'cong':
        return a + b
    
    elif solution == 'tru':
        return a - b
    
    elif solution == 'nhan':
        return a * b
    
    elif solution == 'chia':
        if b == 0:
            return None
        else:
            return a // b
        
    else:
        return 'loix'
    
# hàm ẩn lamda
add = lambda x,y : x + y
print(add)

arr = list(range(1,9))
squares = list(map(lambda x : x**2, arr))   
find_even = list(filter(lambda x: x % 2 == 0, arr))


def square(x):
    return x * x

def apply_func(func, values):
    return [func(v) for v in values]

#partial function
def multiply(x,y):
    return x * y


if __name__=='__main__':
    # read = read_log()
    # for error_line in read:
    #     print(error_line)

    # show_args(1,2,3,4,5,6)
    # show_kargs(
    #     name = 'Minh',
    #     age  = 30
    # )

    # print(count(5,3,'cong'))
    # print(count(4,5,'nhan'))

    # show_all(1,2,3,name = 'Minh',age = '20')

    # introduce('Minh',age = 30, pos = 'ke_toan')
    # combine(5,6,7,8,e=9)

    # print(add(3,5))

    # print(squares)
    # print(find_even)

    # arr = [1,2,3,4,5]
    # print(apply_func(square,arr))

    double = partial(multiply,2)
    print(double(5))

    triple = partial(multiply,3)
    print(triple(2))