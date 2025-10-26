import sys
 
# if len(sys.argv) != 2:
#     raise ValueError('Please provide email-id to send the email.')
# my_num = 0
# my_num = sys.argv[0]
# s = "{:,}".format(my_num)
og = int(sys.argv[1])
sec = og/1000000
mn = sec/60
hr = mn/60


#print (sys.argv[1] "milliseconds")

print ("commafied: {:,}".format(int(og)))
print ("Sec: {:,}".format(int(sec)))
print ("Min: {:,.2f}".format(float(mn)))
print ("Hour: {:,.2f}".format(float(hr)))


# print(s)
