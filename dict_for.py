alien_0 = {'color': 'green', 'points': 5}
alien_1 = {'color': 'yellow', 'points': 10}

aliens = [alien_0, alien_1]

#Accessing key, value
for i in aliens:
    for key, value in i.items():
        print("Key: ", key, "\t" , "Value:", value)

#What if I wanted to access keys only?
#for i in aliens:
    #for key in i.keys():
        #print("Key:", key)

#What if i want to access values only?
#for i in aliens:
    #for key in i.values():
        #print("Value:", value)