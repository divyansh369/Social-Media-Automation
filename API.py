import requests,json

api_url = f"https://jsonplaceholder.typicode.com/todos"
res = requests.get(api_url)

data = res.json()

todo = {
    'title':1,
    'user':'divyansh'
}
print(data)
res = requests.post(api_url,todo)
data = res.json()
print(data)
file_name = f"res_output.json"

with open(file_name,'w') as json_file:
    json.dump(data,json_file,indent=4)
