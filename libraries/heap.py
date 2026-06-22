import heapq
list1=[1,3,5,2,4,6]
list2=[50,55,60]
heapq.heapify(list1)
print(list1)
heapq.heappushpop(list1,90)
print(list1)
print(heapq.nsmallest(len(list1),list1))
 