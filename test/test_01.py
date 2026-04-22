import requests

res = requests.put(url="http://192.168.0.152:9006/api/v1/team", json={"name": "111"}, cookies="ds.sid=ds:sess:387f6d99-ee07-4cd1-9955-c27a2a3945e3; ds.sid.sig=VaNouXG-jP5wGY4hUJ6ZRVt0IAI")

print(res)