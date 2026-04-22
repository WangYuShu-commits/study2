"""
获取绝对路径
"""
import os


def get_abs_path():
    cur_path = os.path.dirname(os.path.realpath(__file__))
    if '\\' in cur_path:
        cur_path = cur_path.replace('\\', '/')
    return cur_path


def get_current_path():
    return os.getcwd()


def getProjectPath():
    return get_abs_path().replace('/pythonProject/common', '/pythonProject')


def get_full_path(par_path):
    if '\\' in par_path:
        par_path = par_path.replace('\\', '/')
    return os.path.join(getProjectPath(), par_path)


if __name__ == "__main__":
    print(getProjectPath())

