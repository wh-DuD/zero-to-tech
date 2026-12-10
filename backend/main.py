from fastapi import FastAPI
# pydantic是管数据的解析和校验, BaseModel是它提供用来声明某一个类型数据长什么样的
from pydantic import BaseModel 
# 中间件
from fastapi.middleware.cors import CORSMiddleware
from pypinyin import lazy_pinyin, Style
from snownlp import SnowNLP
from storage import get_history, save_record, init_db
from datetime import datetime, timezone

init_db()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"], # 现在我后端认可你这个源了
    allow_methods=["GET", "POST"],
)

profile = {
  "heroTitle": "关于我",
  "heroSubtitle": "项目，创意，灵感，心得，我的作品",
  "featuredWork": {
    "kicker": "作品",
    "title": "文字实验室",
    "copy": "拼音和情绪，挖掘中文里的细节",
    "linkLabel": "打开作品",
  },
  "identity": {
    "motto": "已识乾坤大，尤怜草木青",
    "learning": "零到全栈",
  },
}

# 要求提供一个叫text的值, 并且类型是字符串
class AnalyzeRequest(BaseModel):
    text: str

# 装饰器 意思是 往/api/profile这个路径发的GET请求 交给下面这个函数处理
@app.get("/api/profile")
def get_profile():
    return profile

def score_label(score):
    if score >= 0.6:
        return "偏积极"
    elif score <= 0.4:
        return "偏消极"
    else:
        return "中性"

@app.post("/api/analyze")
def analyze(req: AnalyzeRequest): # 定义接收的请求体, 必须是AnalyzeRequest类型的
    text = req.text
    score = round(SnowNLP(text).sentiments, 2) 
    pinyin = "".join(lazy_pinyin(text, style=Style.TONE))
    label = score_label(score)
    created_time = datetime.now(timezone.utc).isoformat(timespec="seconds")
    result = {
        "text": text,
        "score": score,
        "label": label,
        "pinyin": pinyin,
        "created_at": created_time,
    }
    save_record(result)
    return result

@app.get("/api/history")
def history():
    return get_history(10)
