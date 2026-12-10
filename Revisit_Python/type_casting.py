#Typecasting - the process of converting one type of data type to another type of data type
#               str(), int(), float(), bool()

country = "Japan"
avg_age = 48
yenToINR = 2.97
isFavourite = True

print(type(yenToINR))
print(type(isFavourite))  #--> converts True and False into 0 or 1, gives 0 for False and 1 for True

print(float(avg_age))
print(int(yenToINR))  #--> returns the whole integer just before the decimal
print(int(isFavourite))

print(int(country))  # --> Returns ValueError, int() expects an integer as the parameter or string in base10 representation
