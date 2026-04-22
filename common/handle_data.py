import os

import yaml
import json
from common import getcwd
from common.my_log import loggers

class ReadFileData():
    def __init__(self):
        pass

    def load_yaml(self, path):
        file_path = getcwd.getProjectPath() + path
        print(file_path)
        try:
            # log.info('加载{} 文件....'.format(file_path))
            with open(file_path, encoding='UTF-8', errors='ignore') as f:
                data = yaml.safe_load(f)

            # log.info("读到数据yaml数据 == 》》 {}".format(data))
            return data
        except Exception as e:
            loggers.info("无法读取数据，地址 %s" % file_path)

    def load_json(self, path):
        file_path = getcwd.getProjectPath() + path
        try:
            # log.info('加载{} 文件....'.format(file_path))
            with open(file_path, encoding='UTF-8') as f:
                data = json.load(f)

            # log.info("读到数据 == 》》 {}".format(data))
            return data
        except Exception as e:
            loggers.info("无法读取数据，地址 %s" % file_path)


data = ReadFileData()
