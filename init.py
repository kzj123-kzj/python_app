import DAO.user 
import model.user as user


    
# u=DAO.user.getUserById(1)
# print(u.name)
a=DAO.user.deleteUserById(2)
print(a)
u1=user.User()
# u1.name="张三"
# u1.age=18
# u1.id=1
#DAO.user.insertUser(5,"luidhua", 18)
# new_user = DAO.user.getUserById(5)
# new_user.name = "刘德华1111"
# new_user.update()
# print(new_user)
# DAO.user.update(5,"刘德华1111", 18)
#DAO.user.addUserAttribute("user", "phone", "int")
#DAO.user.addUserAttribute("user", "gender", "varchar(10)")
DAO.user.addUserAttribute("user", "createdtime", "datetime")
DAO.user.addUserAttribute("user", "updatedtime", "datetime")



print(123123)