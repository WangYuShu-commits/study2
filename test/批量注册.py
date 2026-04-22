# 批量注册账号
import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


# 传参方式：email_start为邮箱的前缀，mailbox_suffix为邮箱的后缀，number为需要创建的账号个数
# 例如：sign_more(6, "@r.com", 5)
def sign_more(email_start, mailbox_suffix, number):
    url = "http://10.0.0.15:8080/v2/signup"
    # # url = "https://demouser.mockplus.cn/signup"
    # url = "http://192.168.0.152:4004/signup"
    i = 1
    email_start = email_start
    password = "Wuhang@123"
    while i < number:
        email = str(email_start + i) + mailbox_suffix
        data = {"email": email,
                "ignoreCaptcha": "false",
                "password": password
                # "next": "https://demoapp.mockplus.cn/app"
                # "next": "http://app.mockplus.cn/app"g
                # "next": "http://192.168.0.152:3006"
                }
        response = requests.post(url, data=data)


        print(response.text)
        i += 1

if __name__ == '__main__':
    sign_more(1, "@wuhang.com", 500)
