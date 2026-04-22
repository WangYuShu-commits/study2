import requests
from requests import utils
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
# 定义一个函数，用于登录获取cookie，参数为邮箱和密码
# def login(email, password ):
#     # 这里的端口号自己改
#     login_url = "https://app.mockplus.cn/signin"
#     # login_url = f"http://10.0.0.20:8078/v2/webSignin"
#     headers = {
#         "Accept": "*/*; q=0.01"
#     }
#     body = {
#         "account": email,
#         "password": password
#     }
#     try:
#         res = requests.post(url=login_url, headers=headers, data=body)
#         cookies = res.cookies
#         # 将获取的cookie转换为字典
#         cookie = requests.utils.dict_from_cookiejar(cookies)
#         print(cookie)
#         return cookie
#     except Exception as err:
#         print('获取cookie失败：\n{0}'.format(err))


def batch_add_item(id):
    url = 'https://pd.jongde.com/api/v1/app'
    # headers = {
    #     "Accept": "application/json, text/plain, */*; q=0.01",
    #     "Content-Type": "application/json"
    # }
    # cookie = login(email, password)
    cookie = {'ds.sid': 'ds:sess:433f4eed-7abc-4682-b29e-5bab31de2b79', 'ds.sid.sig': 'xwa3qz8-uDk7_qaFovqQp7g4eMw'}

    body = {
	"name": "新项目",
	"visibility": "private",
	"tagID": "all",
	"type": "sub-axure-app",
	"classify": "mockplus",
	"teamID": id
}
    for i in range(1,1000):
    # 这里的body因为是json格式，不能直接用body，需要用json
        res = requests.put(url=url, json=body, cookies=cookie)
        print(res.text)

batch_add_item('urwkwhvoby')
