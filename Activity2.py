class computer:
    __maxprice=900
    def sell(self):
        print(f"Selling price:{computer.__maxprice}")
    
    def setmaxprice(self,price):
        computer.__maxprice=price

c=computer()
c.sell()
c.__maxprice=1000
c.sell()
c.setmaxprice(1000)
c.sell()