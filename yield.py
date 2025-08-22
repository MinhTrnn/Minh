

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
  
gen = generator()
print(list(gen))



