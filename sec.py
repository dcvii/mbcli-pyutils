import sys
 

og = int(sys.argv[1])
sec = og
mn = sec/60
hr = mn/60


print (sys.argv[1])

print ("commafied: {:,}".format(int(og)))
print ("Sec: {:,}".format(int(sec)))
print ("Min: {:,.2f}".format(float(mn)))
print ("Hour: {:,.2f}".format(float(hr)))


# print(s)
