# mysql 数据库链接
import pymysql
# db = pymysql.connect(host='60.170.61.31',user='root',password="shangshuai~O1",database="mvc")
# cursor = db.cursor()
# cursor.execute("SELECT VERSION()")
# data = cursor.fetchall()
# print(data)
# db.close()

def getCursor():
    db = pymysql.connect(host='60.170.61.31',user='root',password="shangshuai~O1",database="mvc")
    cursor = db.cursor()
    return cursor