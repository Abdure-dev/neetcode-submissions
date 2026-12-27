class MinStack:
    def __init__(self):
        self.store: list[int] = []
        self.min_list:list[int] = []
    def push(self, val: int) -> None:
        self.store.append(val)
        if len(self.min_list)==0:
            self.min_list.append(val)
        elif val <= self.min_list[-1]:
            self.min_list.append(val)
        else:
            self.min_list.append(self.min_list[-1])

    def pop(self) -> None:
        if len(self.store) != 0:
            self.store.pop()
        if len(self.min_list) != 0:
            self.min_list.pop()
    def top(self) -> int:
        if len(self.store) !=0:
            return self.store[-1]
        return 0
    def getMin(self) -> int:
        if len(self.min_list) !=0:
            return self.min_list[-1]
        return 0
        
