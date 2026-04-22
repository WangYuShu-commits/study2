
import xlrd2


class ExcelUtil:
    """
    1、注意如果读取xlsx后缀文件，xlrd 的库版本只能使用1.2.0
    使用命令：
    pip uninstall xlrd
    pip install xlrd==1.2.0
    """

    def __init__(self, excel_path, sheet_name=None):
        self.data = xlrd2.open_workbook(excel_path)
        if sheet_name is None:
            self.table = self.data.sheet_by_index(0)
        else:
            self.table = self.data.sheet_by_name(sheet_name)
        self.row_num = self.table.nrows

    @property
    def all_sheet_data(self):
        result = {}
        sheets = self.data.sheet_names()
        for sheet in sheets:
            self.table = self.data.sheet_by_name(sheet)
            result[sheet] = self.dict_data
        return result

    @property
    def dict_data(self):
        row_num = self.table.nrows  # 获取总行数
        col_num = self.table.ncols  # 获取总列数
        # 获取第一行作为key值
        keys = self.get_row_values(0)
        if row_num <= 1:
            print("总行数小于1")
        else:
            r = []
            for i in range(1, row_num):
                s = {}
                # 从第二行取对应values值
                values = self.get_row_values(i)
                for x in range(col_num):
                    s[keys[x]] = values[x]
                r.append(s)
            return r

    # 改进cell_value函数可以识别合并单元格
    def get_cell_value(self, rowx, colx):
        cell_value = self.table.cell_value(rowx, colx)
        ctype = self.table.cell(rowx, colx).ctype
        # 解决整数读取出来变小数的情况
        if ctype == 2 and cell_value % 1 == 0.0:
            cell_value = int(cell_value)
        if cell_value != '':
            cell_value = str(cell_value)
            return cell_value
        merge_ranges = self.table.merged_cells
        for item in merge_ranges:
            # 如果是合并单元格的模式
            if (rowx in range(item[0], item[1])) and (colx in range(item[2], item[3])):
                cell_value = self.table.cell_value(item[0], item[2])
                ctype = self.table.cell(item[0], item[2]).ctype
                if ctype == 2 and cell_value % 1 == 0.0:
                    cell_value = int(cell_value)
        cell_value = str(cell_value)
        return cell_value

    def get_row_values(self, rowx, start_colx=0, end_colx=None):
        """
            获取某一行的值,以列表的形式进行返回
        """
        list_a = []
        if end_colx is None:
            for col in range(start_colx, self.table.ncols):
                list_a.append(self.get_cell_value(rowx, col))
        else:
            for col in range(start_colx, end_colx):
                list_a.append(self.get_cell_value(rowx, col))
        return list_a

    def get_col_values(self, col, start_rowx=0, end_rowx=None):
        """
        :param col: 读取的某一列的值，从0列开始进行计算
        :param start_rowx: 开始行
        :param end_rowx: 结束行
        :return:  以列表的形式返回某一列的值
        """
        cols = self.table.col_values(colx=col, start_rowx=start_rowx, end_rowx=end_rowx)
        return cols


if __name__ == '__main__':
    print(ExcelUtil(r"C:\Users\11264\Desktop\自动化\pythonProject\test_data\test_i_word_add.xls").all_sheet_data)
