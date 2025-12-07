speed_1 = int(input("Enter the speed of the first cyclist: "))
speed_2 = int(input("Enter the speed of the second cyclist: "))
speed_3 = int(input("Enter the speed of the third cyclist: "))

average_speed = (speed_1 + speed_2 + speed_3)/3

if speed_1<average_speed>speed_2>speed_3 or speed_1<average_speed>speed_3<speed_2:
    print("The first cyclist is the slowest")
elif speed_2<average_speed>speed_1>speed_3 or speed_2<average_speed>speed_3<speed_1:
    print("The second cylist is the slowest")
elif speed_3<average_speed>speed_2>speed_1 or speed_3<average_speed>speed_1<speed_2:
    print("The third cylist is the slowest")
else:
    print("Multiple cylist are either slower than the average or equal to it")