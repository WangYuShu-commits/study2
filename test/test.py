
from request_package import MyRequest
from achieve_cookie import *

import random

def GBK2312():
 head = random.randint(0xb0, 0xf7)
 body = random.randint(0xa1, 0xfe)
 val = f'{head:x}{body:x}'
 salt = random.choice(bytes.fromhex(val).decode('gb2312'))
 return salt

sa = []
for i in range(20):
  sa.append(random.choice(GBK2312()))
salt = ''.join(sa)
print(salt)
url ="http://192.168.0.152:5006/api/v1/group"

parm = {
 "moduleID":"design",
 "appID":"i3XwCOXIH",
 "parentID":"",
  "index":0,
"name":salt
}

def design(url,parm):
 requests.put(url=url, json=parm, cookies=login())

for i in range(200):
      GBK2312()
