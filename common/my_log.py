# -*- coding:utf-8 -*-
import logging
import time
import traceback
from common import getcwd
from common.read_config import *


class MyLog:
    def __init__(self):
        now = time.strftime("%Y_%m_%d_%H_%M_%S")
        output = os.path.abspath(getcwd.get_full_path('test_report/output'))
        path = os.path.join(output, 'Logs')
        if not os.path.exists(output):
            os.makedirs(output)
            os.makedirs(path)
        elif not os.path.exists(path):
            os.makedirs(path)
        self.log_path = os.path.join(path, 'log_file_%s.txt' % now)
        self.cfg = ReadCfg('config.ini')

    def my_log(self, level, msg):
        # 创建一个日志收集器并命名
        logger = logging.getLogger(self.cfg.get_cfg('LOGS', 'logger_name'))
        logger.setLevel(self.cfg.get_cfg('LOGS', 'log_level'))  # 设置收集器的级别
        # 设置输出格式
        s = traceback.extract_stack()
        temp = s[-3]
        file = os.path.basename(temp[0])
        line = temp[1]
        fun = temp[2]
        # print(file, line, fun)
        flf = ' - file:%s - line:%s - function:%s' % (file, line, fun)
        formatter = logging.Formatter('%(asctime)s' + flf + ' - %(levelname)s - 日志信息:%(message)s')
        # 指定输出渠道，输出到控制台
        ch = logging.StreamHandler()  # 输入到控制台
        ch.setLevel(self.cfg.get_cfg('LOGS', 'console_handle'))  # 设置输出渠道的级别；
        # 如果收集器中的级别与输出渠道级别不同，取两者的交集
        ch.setFormatter(formatter)  # 日志输出时，按指定的输出格式输出

        # 输出到本地文件
        fh = logging.FileHandler(self.log_path, encoding='utf-8')  # 输出到本地log_file文档中；日志中有中文，需要设置编码
        fh.setLevel(self.cfg.get_cfg('LOGS', 'file_handle'))  # 输出级别为debug
        fh.setFormatter(formatter)  # 日志输出时，按指定的输出格式输出

        # 对接:收集器与输出渠道
        logger.addHandler(ch)
        logger.addHandler(fh)

        if level == 'DEBUG':
            logger.debug(msg)
        elif level == 'INFO':
            logger.info(msg)
        elif level == 'WARNING':
            logger.warning(msg)
        elif level == 'ERROR':
            logger.error(msg)
        elif level == 'CRITICAL':
            logger.critical(msg)
        # 将渠道移除
        logger.removeHandler(ch)
        logger.removeHandler(fh)
        fh.close()

    def debug(self, msg):
        self.my_log('DEBUG', msg)

    def info(self, msg):
        self.my_log('INFO', msg)

    def warning(self, msg):
        self.my_log('WARNING', msg)

    def error(self, msg):
        self.my_log('ERROR', msg)

    def critical(self, msg):
        self.my_log('CRITICAL', msg)


# 设置全局变量
loggers = MyLog()
