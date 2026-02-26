class HashMap():
    def __init__(self, bucket:int):
        self._bucket = bucket
        self.size = 0
        self.table = [[] for _ in range(self._bucket)]
    
    @property
    def load_factor(self) -> float:
        return self.size / self._bucket


    def hash_function(self, key) -> int:
        return (hash(key) % self._bucket)

    def insert(self, key, value):

        if self.load_factor > 0.7:
            self.resize() # then continues expecting the table is resized

        index = self.hash_function(key)

        bucket = self.table[index]

        for i, (stored_key, _) in enumerate(bucket):
            if key == stored_key:
                bucket[i] = (key, value)
                return
        bucket.append((key,value))
        self.size += 1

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
                self.size -= 1
                
    def resize(self):

        self._bucket *= 2

        new_table = [[] for _ in range(self._bucket)]

        for bucket in self.table:
            for stored_key, stored_value in bucket:
                index = self.hash_function(stored_key)
                bucket = new_table[index]
                bucket.append((stored_key,stored_value))


        self.table = new_table

        print(self.table)


    def display(self):
        print(self._bucket)
        print(self.size)
    
myhashmap = HashMap(4)

myhashmap.insert("france", "paris")
myhashmap.insert("sdafsdd", "dafsdfsd")
myhashmap.insert("germany", "berlin")
myhashmap.insert("italy", "rome")
myhashmap.insert("spain", "madrid")
myhashmap.insert("portugal", "lisbon")
myhashmap.insert("greece", "athens")
myhashmap.insert("poland", "warsaw")
myhashmap.insert("sweden", "stockholm")
myhashmap.insert("norway", "oslo")
myhashmap.insert("denmark", "copenhagen")
myhashmap.insert("netherlands", "amsterdam")
myhashmap.insert("belgium", "brussels")
myhashmap.insert("austria", "vienna")
myhashmap.insert("switzerland", "bern")
myhashmap.insert("czechia", "prague")
myhashmap.insert("hungary", "budapest")
myhashmap.insert("romania", "bucharest")
myhashmap.insert("slovenia", "ljubljana")
myhashmap.insert("croatia", "zagreb")
myhashmap.insert("serbia", "belgrade")
myhashmap.insert("ukraine", "kyiv")





myhashmap.display()

