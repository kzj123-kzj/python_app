class User:
    def __init__(self, id=None, name=None, age=None, phone=None,gender=None, createdtime=None, updatedtime=None ):
        self.id = id
        self.name = name
        self.age = age
        self.phone = phone
        self.gender = gender
        self.createdtime = createdtime
        self.updatedtime = updatedtime

    def __repr__(self):
        return f"User(id={self.id}, name='{self.name}', age={self.age}, phone={self.phone}, gender={self.gender}, createdtime={self.createdtime}, updatedtime={self.updatedtime})"