from fastapi import FastAPI
# pydantic是管数据的解析和校验, BaseModel是它提供用来声明某一个类型数据长什么样的
from pydantic import BaseModel 

app = FastAPI()

profile = {
    "heroTitle": "关于我",
    "heroSubtitle": "项目，创意，灵感，心得，我的作品",
}

# 要求提供一个叫text的值, 并且类型是字符串
class AnalyzeRequest(BaseModel):
    text: str

# 装饰器 意思是 往/api/profile这个路径发的GET请求 交给下面这个函数处理
@app.get("/api/profile")
def get_profile():
    return profile

@app.post("/api/analyze")
def analyze(req: AnalyzeRequest): # 定义接收的请求体, 必须是AnalyzeRequest类型的
    return {
        "text": req.text,
        "score": 0.5,
        "lable": "偏平静",
        "pinyin": "待办",
    }