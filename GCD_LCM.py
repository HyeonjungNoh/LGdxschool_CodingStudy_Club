a , b = map(int, input().split()) #  두 정수를 입력받아 a와 b에 저장

def gcd(a,b): # 최대공약수 구하는 함수
    while b != 0:
        a, b = b, a % b
    return a 

def LCM(a, b): # 최소공배수를 구하는 함수 
    lcm = (a * b) //gcd(a,b)

    return lcm

result1 = gcd(a,b)
result2 = LCM(a,b)

print(result1)
print(result2)

# 최대공약수(GCD): 두 수의 공통 약수 중 가장 수
#      - 가장 일반적이고 효율적인 방법:  유클리드 호제법
#      - 큰수에서 작은 수를 나눴을때 나머지가 0이 될 때 까지 계산하는 방법

# 최소공배수(LCM): 두 수의 공통 배수 중 가장 작은 수
#      -  두 수의 곱을 최대공약수로 나누면 최소공배수 나옴.