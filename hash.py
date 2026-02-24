class HashMap():
    def __init__(self, bucket:int):
        self._bucket = bucket
        self.table = [[] for _ in range(bucket)]


    def hash_function(self, key):
        return (hash(key) % self._bucket)

    def insert(self, key, value):

        index = self.hash_function(key)

        bucket = self.table[index]

        for i, (stored_key, _) in enumerate(bucket):
            if key == stored_key:
                bucket[i] = (key, value)
                return
        bucket.append((key,value))
        
    def lookup(self, key):
        index = self.hash_function(key)

        bucket = self.table[index]

        for stored_key, stored_value in bucket:
            if key == stored_key:
                return stored_value


    def delete(self, key):
        index = self.hash_function(key)
        bucket = self.table[index]

        print(bucket)

        for i, (stored_key, _) in enumerate(bucket):
            if key == stored_key:
                bucket.pop(i)
                print(bucket)
                

    def display(self):
        print(self.table)
    
myhashmap = HashMap(4)

myhashmap.insert("france", "paris")


myhashmap.display()