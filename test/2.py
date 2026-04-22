# 通过邮箱功能批量添加团队成员
# 实现步骤：
# 1、获取cookie
# 2、传参

import requests
from achieve_cookie import *


# 定义一个函数，用于批量新增账号，参数为邮箱、密码和需要的账号数量
def invite_member(email, password, teamid,members):
    '''

    :param email: 账号
    :param password:密码
    :param teamid:对应的团队id
    :param port:测试服的端口号
    :param number:需要添加的成员数量
    :return:打印了cookie 返回了接口返回的json数据
    '''

    # 一样的修改端口号和团队ID
    invite_member_url = "https://app.mockplus.cn/api/v1/team/{teamid}/members"
    #invite_member_url = f"http://10.0.0.20:8078/api/v1/team/{teamid}/members"
    # invite_member_url = f"https://app.mockplus.cn/api/v1/team/{teamid}/members"
    print(invite_member_url)
    headers = {
        "Accept": "application/json, text/plain, */*; q=0.01",
        "Content-Type": "application/json"
    }
    # 以下一段代码用于生成一个json
    # body是请求体，接口的body格式：{"code":0,"message":"成功","payload":{"successMembers":[],"existsMembers":[],"unregistered":
    # [{"email":"111a@qq.com","name":"q","role":"member","groupID":0,"teamID":"tojdphorgm"}],"rejectedMembers":[]}}

    body = {}
    member = []
    member_every = {}
    cooike = 'Hm_lvt_b841bfdaf777e28ec4422b63b9829505=1669981502; Hm_lvt_81d7376e9d7c80e092537a8173ad6fa7=1669981503; ds.sid=ds:sess:c20ce432-8a1f-4d64-98dd-3642df132531; ds.sid.sig=kZOhVLkmfRxnOn27LnsMRxn7QMw; mockuuid=ecf9cb31-79d1-4d66-aee1-6d522a10311e; mockuuid.sig=DmtudwCzSd1so644Ifa9P-q-ras; lang=zh-cn; io=3imaRSrh5eMNwq5dAABz'
    for i in range(1, members):
        member_every["email"] = str(i) + "@wuhang.com"
        member_every["name"] = str(i)
        member_every["role"] = "Guest"
        member_every["groupID"] = 0
        member.append(member_every)
        member_every = {}
    body["members"] = member
    # cookie = login()
    # 这里的body因为是json格式，不能直接用body，需要用json
    res = requests.put(url=invite_member_url, json=body, cookies=cooike)
    print(res.text)



# 调用，执行这里就可以了，参数为邮箱、密码和需要的账号数量
# 如果执行完成之后没有那么多成员，检查一下是不是没这些账号，执行另一个脚本创建账号
# 这接口有坑，100个成员不行，50个可以，下次把接口写到for循环里面去
if __name__ == '__main__':

    invite_member("11264363@qq.com", 'Wuhang@123', 'uknnwsihhg',10)
