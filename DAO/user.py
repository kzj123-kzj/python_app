import DAO.init
import model.user 

def getUserById(id):# 根据id获取user对象
    sql = f"SELECT * FROM user WHERE id={id}"
    cu=DAO.init.getCursor()
    cu.execute(sql)
    u =model.user.User()
    res=cu.fetchone()
    u.id=res[0]
    u.name=res[1]
    u.age=res[2]
    return u

# 删除指定id的用户
def deleteUserById(id):
    cu = DAO.init.getCursor()
    sql = f"DELETE FROM user WHERE id={id}"
    cu.execute(sql)
    cu.connection.commit()  # 提交事务
    cu.close()  # 关闭游标
    return cu.rowcount  # 返回删除的行数

# 插入用户
def insertUser(id, name, age):
    cu = DAO.init.getCursor()
    sql = f"INSERT INTO user (id, name, age) VALUES ({id}, '{name}', {age})"
    cu.execute(sql)
    cu.connection.commit()  # 提交事务
    cu.close()  # 关闭游标
    return cu.rowcount  # 返回插入的行数

      
# 修改用户信息
def update(id, name, age):
    cu = DAO.init.getCursor()
    sql = f"UPDATE user SET name='{name}', age={age} WHERE id={id}"
    cu.execute(sql)
    cu.connection.commit()  # 提交事务
    cu.close()  # 关闭游标
    return cu.rowcount  # 返回更新的行数

# 增加用户属性
def addUserAttribute(biaoming, attribute, type):
    cu = DAO.init.getCursor()
    sql = f"ALTER TABLE {biaoming} ADD COLUMN {attribute} {type}"
    cu.execute(sql)
    cu.connection.commit()  # 提交事务  
    cu.close()  # 关闭游标
    return cu.rowcount  # 返回修改的行数