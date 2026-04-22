import pymysql



#! /usr/bin/env python
# -*- coding: utf-8 -*-
# __author__ = "伍航"
# Date: 2022/12/14

from read_config import ReadCfg



class MysqlConnect:

    def __init__(self,port = 3306,charset = "utf8"):
        cfg = ReadCfg('config.ini')
        self.host =cfg.get_cfg('db', 'host')
        self.port =port
        self.user = cfg.get_cfg('db', 'user')
        self.password = cfg.get_cfg('db', 'passwd')
        self.database =cfg.get_cfg('db', 'db')
        self.charset = charset

    def __connet(self,cursor=None):
        self.conn = None
        self.cursor = None
        self.conn = pymysql.connect(host=self.host,
                                    user = self.user,
                                    password= self.password,
                                    database= self.database,
                                    port = self.port,
                                    charset=self.charset,
                                    )
        self.cursor = self.conn.cursor(cursor)

    def __del__(self):
        """
        释放资源
        :param self:
        :return:
        """
        try :
            self.cursor.close()
        except :
           pass

    #元组形式返回查询
    def sql_select(self,sql):
            self.__connet()
            self.cursor.execute(sql)
            rs = self.cursor.fetchall()
            return rs

    # 字典形式返回查询
    def sql_select_dict(self, sql):
        self.__connet(cursor = pymysql.cursors.DictCursor )

        self.cursor.execute(sql)
        rs = self.cursor.fetchall()
        return rs

    # insert, update, delete方法
    def sql_iud(self, sql):
        try:
            self.cursor.execute(sql)
            self.conn.commit()
        except pymysql.IntegrityError as ErrInfo:
            print(ErrInfo)
            pass


if __name__ == '__main__':
    print(MysqlConnect().sql_select_dict("select * from team"))




