from common.getcwd import getProjectPath
from common.excle_utils import ExcelUtil
from common.request_package import MyRequest
from common.MongoDbConnect import MongoDBHelper
from common.mongdb_assert import assert_db
import pytest
import json


data_path = r"/test_data/test_i_word_add.xls"
doo_test_data = ExcelUtil(getProjectPath()+data_path, "Sheet1").dict_data
url = r"/v1/app"


class TestAddWord:

    @pytest.mark.parametrize("info", doo_test_data)
    def test_02(self, info):
        res = MyRequest().put(url=url, json=eval(info["params"]))
        assert res.status_code == eval(info["status_code"])
        project_id = json.loads(res.text)["payload"]['_id']
        db_result = MongoDBHelper().select_all_collection(collection_name="apps",  condition ={"_id":project_id})
        assert_db(db_result, eval(info["expected_result"]. replace("\n", "").strip()))

pytest.main(["-s", 'test_i_wored_add.py'])









