from typing import MutableSequence, TypeVar
T= TypeVar("T")

def hiService(name: str = "World")->str:
    return f"Hi, {name}!"


def sortService(listInput: MutableSequence[T])-> MutableSequence[T]:

    n = len(listInput)
    for i in range(n-1):
        mark = i
        for x in range(i+1,n):
            if(listInput[x] < listInput[mark]):
                mark = x

        temp = listInput[i]
        listInput[i] = listInput[mark]
        listInput[mark] = temp

    return listInput
    # javax->jakarta
    # swagger
    # -Dspring.config.location=config/cn/dev/
    # ms-forex-cn

    # develop/jdk17
