"""6.=========================================
MOBILE APP DOWNLOAD COUNTER
===========================

Downloads received from different cities:

cities = ["Indore","Bhopal","Indore","Pune","Delhi","Pune","Indore"]

Write a program to:

* Count downloads city-wise.
* Display city with maximum downloads.

Sample Output:
{'Indore':3,'Bhopal':1,'Pune':2,'Delhi':1}
Most Downloads : Indore"""
#________________________________________________________________________

cities = ["Indore","Bhopal","Indore","Pune","Delhi","Pune","Indore"]
d = {}
for x in cities:
	d[x] = d.get(x,0)+1
most = d[0]
for k,v in d.items():
	if v > d[most]:
		d = k
print(d)
print("Most Downlaods:",most)