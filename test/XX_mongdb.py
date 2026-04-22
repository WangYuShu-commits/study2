import sys
from pymongo import MongoClient
from common.read_config import ReadCfg
cfg = ReadCfg('config.ini')
host = cfg.get_cfg('mongdb', 'host')
db = cfg.get_cfg('mongdb', 'db')


class MongoDBHelper(object):

    def __init__(self, db=db, uri=host):
        '''初始化连接'''
        self.connect_client = MongoClient(uri)
        self.mydb = self.connect_client[db]  # 连接指定数据库

    def select_one_collection(self,collection_name):
        #我们可以使用 find_one() 方法来查询集合中的一条数据
       try:
           result = self.mydb[collection_name].find_one()
           return result
       except TypeError as e:
           print('查询条件只能是dict类型')
           return None

    def select_all_collection(self, collection_name, value=None):
        #查询满足条件所有数据，放到列表中
        try:
            result = [i for i in self.mydb[collection_name].find(value)]
            return result
        except TypeError as e:
            print('查询条件只能是dict类型')
            return None

    def insert_collection(self, collection_name, value):  # 单个插入
        mycol = self.mydb[collection_name]
        mycol_id = mycol.insert_one(value)
        return mycol_id.inserted_id  # 返回insert_id，即插入文档的id值

    def insert_batch_collection(self, collection_name, value_list):  # 批量插入
        mycol = self.mydb[collection_name]
        mycol_id = mycol.insert_many(value_list)
        return mycol_id.inserted_ids

    def select_page_query(self, collection_name, query_filter=None, page_size=10, page_no=1):
        '''
        pymongo 分页查询
        :param collection_name:
        :param query_filter:
        :param page_size:
        :param page_no:
        :return:
        '''
        my_col = self.mydb[collection_name]
        try:
            skip = page_size * (page_no - 1)
            results = my_col.find(query_filter).limit(page_size).skip(skip)
            page_result = [i for i in results]
            return page_result
        except TypeError as e:
            print('查询出错')
            return None

    def select_count_all(self, collection_name):
        '''
        统计集合中文档总量
        :param collection_name:
        :return:
        '''
        my_col = self.mydb[collection_name]
        try:
            result = my_col.count()
            return result
        except TypeError as e:
            print('统计出错')
            return 0

    def update_one_collecton(self, collection_name, search_col, update_col):
        '''该方法第一个参数为查询的条件，第二个参数为要修改的字段。
            如果查找到的匹配数据多余一条，则只会修改第一条。
            修改后字段的定义格式： { "$set": { "alexa": "12345" } }'''
        my_col = self.mydb[collection_name]
        try:
            relust = my_col.update_one(search_col, update_col)
            return relust
        except TypeError as e:
            print('查询条件与需要修改的字段只能是dict类型')
            return None

    def update_batch_collecton(self, collection_name, search_col, update_col):
        '''批量更新数据'''
        my_col = self.mydb[collection_name]
        try:
            relust = my_col.update_many(search_col, update_col)
            return relust
        except TypeError as e:
            print('查询条件与需要修改的字段只能是dict类型')
            return None

    def delete_one_collection(self, collection_name, search_col):  # 删除集合中的文档
        my_col = self.mydb[collection_name]
        try:
            relust = my_col.delete_one(search_col)
            return relust
        except TypeError as e:
            print('查询条件与需要修改的字段只能是dict类型')
            return None

    def delete_batch_collection(self, collection_name, search_col):  # 删除集合中的多个文档
        '''删除所有 name 字段中以 F 开头的文档:{ "name": {"$regex": "^F"} }
        删除所有文档：{}'''
        my_col = self.mydb[collection_name]
        try:
            relust = my_col.delete_many(search_col)
            return relust
        except TypeError as e:
            print('查询条件与需要修改的字段只能是dict类型')
            return None

    def __del__(self):
        self.connect_client.close()
        return 'mongo连接已关闭'






if __name__ == '__main__':
    print(MongoDBHelper().select_all_collection(collection_name="apps", value={"_id": "5z1CO8ayj"}))
