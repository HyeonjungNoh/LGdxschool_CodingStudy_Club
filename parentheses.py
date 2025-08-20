T = int(input())

test_case = []

for _ in range(T): 
    str = input().strip() # 한 줄 입력 받고 개행 제거
    test_case.append(str)


for tc in test_case: # 전체 순회
    stack = []
    ok = True

    for ch in tc:
        if ch == "(":
            stack.append('(')
        
        else:
            if not stack: # 비어 있으면 매칭 불가
                ok = False
                break
            stack.pop()

    if ok == True and len(stack) == 0: # 매칭 불가 상황(")" 먼저 오는 경우)과 비어 있는지 둘다 확인
        print("YES")
    else:
        print("NO")

