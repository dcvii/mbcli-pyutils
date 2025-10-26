import sys
 
# if len(sys.argv) != 2:
#     raise ValueError('Please provide email-id to send the email.')
# my_num = 0
# my_num = sys.argv[0]
# s = "{:,}".format(my_num)
og = int(sys.argv[1])
kb = og/1024
mb = kb/1024
gb = mb/1024
tb = gb/1024

print (sys.argv[1])

print ("commafied: {:,}".format(int(og)))
print ("KB: {:,}".format(int(kb)))
print ("MB: {:,}".format(int(mb)))
print ("GB: {:,.2f}".format(float(gb)))
print ("TB: {:,.4f}".format(float(tb)))

# print(s)
