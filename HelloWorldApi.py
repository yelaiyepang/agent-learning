from fastapi import FastAPI

#FastAPI实例
app = FastAPI()   

# 定义一个路由：当访问根路径 "/" 时触发
@app.get("/")
def read_root():
    return {"message": "Hello World"}