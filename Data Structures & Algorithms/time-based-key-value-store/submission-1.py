class TimeMap:

    def __init__(self):
        self.key_value:dict[string,list[list[string,int]]] = {}
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.key_value:
            self.key_value[key] = []
        self.key_value[key].append([value,timestamp])

    def get(self, key: str, timestamp: int) -> str:
        res = ""
        values = self.key_value.get(key,[])
        left,right = 0, len(values) - 1

        while left <= right:
            m = (left + right)//2

            if values[m][1] <= timestamp:
                res = values[m][0]
                left = m + 1
            else:
                right = m - 1
        return res

        
