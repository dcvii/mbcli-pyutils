import sys
 
# if len(sys.argv) != 2:
#     raise ValueError('Please provide email-id to send the email.')
# my_num = 0
# my_num = sys.argv[0]
# s = "{:,}".format(my_num)
og = int(sys.argv[1])
day = og*8
wk = day*5
mn = wk*4.2
yr = wk*52

print (sys.argv[1])

print ("commafied: {:,}".format(int(og)))
print ("DAY: {:,}".format(int(day)))
print ("WEEK: {:,}".format(int(wk)))
print ("MONTH: {:,.2f}".format(float(mn)))
print ("YEAR: {:,.4f}".format(float(yr)))

# print(s)
