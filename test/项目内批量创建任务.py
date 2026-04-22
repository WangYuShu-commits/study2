
import requests
from requests import utils
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
#
# 定义一个函数，用于登录获取cookie，参数为邮箱和密码
def login(email, password ):
    # 这里的端口号自己改
    login_url = "http://10.0.0.20:8099/signin"
    # login_url = f"http://10.0.0.20:8078/v2/webSignin"
    headers = {
        "Accept": "*/*; q=0.01"
    }
    body = {
        "account": email,
        "password": password
    }
    try:
        res = requests.post(url=login_url, headers=headers, data=body)
        cookies = res.cookies
        # 将获取的cookie转换为字典
        cookie = requests.utils.dict_from_cookiejar(cookies)
        print(cookie)
        return cookie
    except Exception as err:
        print('获取cookie失败：\n{0}'.format(err))

def batch_add_task(appid):
    url = 'http://10.0.0.20:8099/api/v1/task'
    # headers = {
    #     "Accept": "application/json, text/plain, */*",
    #     "Content-Type": "application/json"
    # }
    # cookie = login("t1@qq.com", 12345678)
    # print(cookie)
    cookie = {'ds.sid' : 'ds:sess:13137e52-7cb7-4a1a-b643-27b011acd16c', 'ds.sid.sig' : 'M4VS1b6znV0Oe0ad132ywPGff1g', 'mockuuid':'09d81dc4-9038-43ae-a9a9-80cc7f9c910f', 'mockuuid.sig':'qw6ZJFNS9BrnysFwNCEV8nYbIhE'}

    # body = {"teamID":"sxuqambpen","title":"测试{}","description":"","appID":"3aZQsgd3Fdb","taskGroupID":"MyCreate","designStatusID":"lJJbzLDhZJ","owners":[],"expectedDeliveryDate":"2023-06-08 14:25:54"}
    for i in range(1,2000):
    # 这里的body因为是json格式，不能直接用body，需要用json
        body = {"teamID": "sxuqambpen", "title": f"测试{i}", "description": "", "appID": f"{appid}",
            "taskGroupID": "MyCreate", "designStatusID": "lJJbzLDhZJ", "owners": [],
            "expectedDeliveryDate": "2023-06-08 14:25:54"}
        res = requests.put(url=url, json=body, cookies=cookie)
        print(res.text)
if __name__ == '__main__':

    batch_add_task('3aZQsgd3Fdb')