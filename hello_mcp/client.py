import requests
url="http://localhost:8000/mcp/"

headers = {
    "Accept": "application/json,text/event-stream"}

body ={
    "jsonrpc": "2.0",
    "methods": "tools/list",
    "id": 1,
    "params": {} 
    

}
response=requests.post(url,json=body,headers=headers)
print(response.text) 
