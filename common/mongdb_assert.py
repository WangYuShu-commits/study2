
import datetime
def assert_db(db_data, expect_data, not_check_len=None):
    """
    根据预期结果expect_data校验数据库的值,expect_data中不存在的字段,则不校验。一般应用于导文件后有多条数据需要校验这种场景
    :param db_data:  数据库查询出来的结果，list[dict{},dict{}]
    :param expect_data: 预期结果，list[dict{},dict{}]
    :param not_check_len: 是否校验预期结果的长度，不为空则=不校验
    :return:
    """
    if not db_data or not expect_data:  # 当数据库和预期结果任意一个是空，则校验其是不是都为空
        assert db_data == expect_data, "预期结果与数据库不一致\n预期结果为'{0}'\n实际结果为'{1}'".format(str(expect_data), str(db_data))
    else:  # 都不为空，校验具体的值
        keys = list(expect_data[0].keys())
        keys_db = list(db_data[0].keys())
        for info in db_data:
            for key in keys_db:
                if key not in keys:
                    del info[key]
                elif isinstance(info[key], datetime.datetime):
                    info[key] = str(info[key])
        for info in expect_data:
            for key in keys:
                if isinstance(info[key], datetime.datetime):
                    info[key] = str(info[key])
        if not not_check_len:
            assert len(db_data) == len(expect_data), '数据库数据条数与预期不符'
        for info in expect_data:
            assert info in db_data, "预期结果在数据库未找到，预期结果为'{0}'\n数据库的数据为'{1}'".format(info, db_data)

def assert_db_by_table(db_table=None, db_data=None, expect_data=None, not_check_len=None):
    """
    :param db_table: 待校验的表名
    :param db_data:  数据库查询出来的结果，dict{表1:[数据1],[数据2]],表2:[数据1],[数据2]}
    :param expect_data: excel里维护的预期结果，dict{表1:[数据1],[数据2]],表2:[数据1],[数据2]}
    :return:
    """

    if not db_data or not expect_data:  # 当数据库和预期结果任意一个是空，则校验其是不是都为空
        return
    if not db_table:  # 不传入db_table,默认校验预期结果的所有表
        db_tables = list(expect_data.keys())
    else:
        db_tables = [db_table]
    for db_table in db_tables:
        db_data_detail = db_data.get(db_table)
        expect_data_detail = expect_data.get(db_table)
        db_data_detail = db_data_detail if db_data_detail else None
        expect_data_detail = expect_data_detail if expect_data_detail else None
        assert_db(db_data_detail, expect_data_detail, not_check_len)

assert_db([],[])

