from fastapi import FastAPI
from app.routers import fastapicontroller

app = FastAPI()


app.include_router(fastapicontroller.router)


# print(1+1)

# x = ["a", "b", "c"]
# print(type(x))

# for a in x:
#     print(a)

# def hello(name):
#     print("Hi " + name + "!")

# hello('Henry')
