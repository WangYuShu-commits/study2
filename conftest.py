
import requests
from requests import utils
from common.read_config import ReadCfg
import yaml
from common.getcwd import getProjectPath
import pytest


@pytest.fixture(autouse=True)
def login():
    cfg = ReadCfg('config.ini')
    test_url = cfg.get_cfg('test', 'test_url')
    email = cfg.get_cfg('test', 'email')
    password = cfg.get_cfg('test', 'password')
    body = {
        "account": email,
        "password": password
    }
    try:
       res = requests.post(test_url, data=body)
       if res:
            cookies = res.cookies
            # 将获取的cookie转换为字典
            cookie = requests.utils.dict_from_cookiejar(cookies)
            t_data = {
                "cooike": cookie
            }

            with open(getProjectPath() + "/config/cooike.yaml", "w", encoding="utf-8") as f: #把cooike写入YAML
                yaml.dump(data=t_data, stream=f, allow_unicode=True)
       elif "message" in res.text:
            return "登录不成功,请检查配置url或者登录密码"

    except Exception as err:
        print('获取cookie失败：\n{0}'.format(err))
        return "登录异常"



if __name__ == '__main__':
    login()



