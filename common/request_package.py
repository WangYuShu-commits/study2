import requests
import urllib3
from common.read_config import ReadCfg
import yaml
from common.getcwd import getProjectPath
from common.my_log import loggers


class MyRequest(object):

    def __init__(self):
        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
        requests.DEFAULT_RETRIES = 4
        cfg = ReadCfg('config.ini')
        self.envir_url = cfg.get_cfg('test', 'url')
        self.ss = requests.session()
        self.header = {
            "Accept": "*/*; q=0.01"
        }

    def get_cooike(self):
        file_path = getProjectPath() + r"/config/cooike.yaml"
        try:
             with open(file_path, encoding='UTF-8', errors='ignore') as f:
                    data = yaml.safe_load(f)
             return data['cooike']
        except Exception as e:
                loggers.info("无法读取数据，地址 %s" % file_path)

    def get(self,url, **kwargs):
        res = self.ss.get(self.envir_url+url, headers=self.header,cookies=self.get_cooike(), verify=False, **kwargs)
        return res

    def post(self, url, **kwargs):
        res = self.ss.post(self.envir_url+url, headers=self.header, cookies=self.get_cooike(),verify=False, **kwargs)
        return res

    def put(self, url, **kwargs):
        res = self.ss.put(self.envir_url+url, headers=self.header ,cookies=self.get_cooike(),verify=False, **kwargs)
        return res

    def delete (self, url, **kwargs):
        res = self.ss.delete(self.envir_url+url, headers=self.header,cookies=self.get_cooike(), verify=False, **kwargs)
        return res

    def patch(self, url, **kwargs):
        res = self.ss.patch(self.envir_url+url, headers=self.header,cookies=self.get_cooike(), verify=False, **kwargs)
        return res


if __name__ == '__main__':

    url = r"/v1/prdDoc/getPrdDocStatus/NJByvYMSsU/DqQ0ZNxYe"
    print(MyRequest().get(url).text)



