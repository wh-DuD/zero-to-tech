from http.server import BaseHTTPRequestHandler, HTTPServer
import json

profile = {
    "heroTitle": "关于我",
    "heroSubtitle": "项目，创意，灵感，心得，我的作品",
}

# 定义接口
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/profile":
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            body = json.dumps(profile, ensure_ascii=False) # 让中文原样输出
            self.wfile.write(body.encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()

print("后端已启动: http://localhost:8000/api/profile")
# 运行服务器 监听端口
HTTPServer(("", 8000), Handler).serve_forever()


""" curl -v http://localhost:8000/api/profile
* Host localhost:8000 was resolved.                                                                              
* IPv6: ::1                                                                                                      
* IPv4: 127.0.0.1                                                                                                
*   Trying [::1]:8000...                                                                                         
*   Trying 127.0.0.1:8000...                                                                                     
* Established connection to localhost (127.0.0.1 port 8000) from 127.0.0.1 port 62810                            
* using HTTP/1.x                                                                                                 
> GET /api/profile HTTP/1.1                                                                                      
> Host: localhost:8000                                                                                           
> User-Agent: curl/8.18.0                                                                                        
> Accept: */*                                                                                                    
>                                                                                                                
* Request completely sent off                                                                                    
* HTTP 1.0, assume close after body
< HTTP/1.0 200 OK
< Server: BaseHTTP Python/3.15.3
< Date: Wed, 09 Dec 2026 08:36:57 GMT
< Content-type: application/json
< 
{"heroTitle": "关于我", "heroSubtitle": "项目，创意，灵感，心得，我的作品"}* shutting down connection #0
"""