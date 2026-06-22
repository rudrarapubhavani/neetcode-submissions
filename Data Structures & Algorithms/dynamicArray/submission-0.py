class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity= capacity
        self.length =0
        if self.capacity >0:
            self.arr= [0] * self.capacity

        


    def get(self, i: int):
        return self.arr[i]
       


    def set(self, i: int, n: int):
        self.arr[i]=n
      


    def pushback(self, n: int):
        if self.capacity == self.length:
            self.resize()
       
        self.arr[self.length] = n
        self.length +=1

        


    def popback(self):
        if self.length > 0:
            self.length -=1
        return self.arr[self.length]
       
 

    def resize(self):
        self.capacity= 2 * self.capacity
        new_arr= [0] * self.capacity
        for i in range(self.length):
            new_arr[i]= self.arr[i]

        self.arr= new_arr
        


    def getSize(self):
        return self.length
        
        
    
    def getCapacity(self):
        return self.capacity
        
