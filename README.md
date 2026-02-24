a hashmap is a data structure that maps keys to values


input 
key -> hash function -> store in bucket based on hash

lookup 

key - compute index -> check in bucket -> get value




collisons wont happen if we have a list, since its dynamic. append will add it dynamically, one after another 


n = total keys 
m = number of buckets 

average chain legnth (a) = n / m 


(loop through n)
probability of no collision = (m - (n - 1)) / m 

first key is trivial no collision at all. 




O(1 + a ) = time it takes to look through. 

p(collision) = 1 - p(no collison)


resizing is a big part of a hasmap, it should keep it according to a. otherwise different buckets will take different time.

missing: 
- resizing 
- linked lists 
- numba 
- (probably a lot more)

