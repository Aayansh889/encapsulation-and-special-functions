class myclass:
    _privatevar=27

    def __privatemeth(self):
        print("I'm inside class myclass")

    def hello(self):
        print("Private variable=",myclass._privatevar)
obj=myclass()
obj.hello()
obj.__privatemeth