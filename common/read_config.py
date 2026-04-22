
from configparser import ConfigParser
import os


class ReadCfg:
    def __init__(self, file):   # file：需读取的配置文件名，不需要包含路径
        path = os.path.dirname(os.path.realpath(__file__))
        path = path.replace('common', 'config')
        self.conf_file = path + "/" + file
        self.cfg = ConfigParser()
        self.cfg.read(self.conf_file, encoding="utf-8-sig")

    def get_cfg(self, title, item):
        """title：配置项名称，item：配置子项名"""
        values = self.cfg.get(title, item)
        return values

    def set_config(self,title,item,value):
        if not self.cfg.has_section(title):
            self.cfg.add_section(title)
        self.cfg.set(title,item,value)
        with open(self.conf_file, mode="w", encoding="utf-8-sig") as f:
            self.cfg.write(f)

if __name__ == "__main__":
    x = ReadCfg('config.ini')
    print(x.get_cfg('test','test_url'))