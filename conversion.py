
distance = float(input("Enter your distance: "))
Unit = input("Miles or Kilometer? (mi or km): ")


if  Unit in ("km" , "kilometer"):
     distance = distance * 0.621371
     print(f"{distance} miles")
elif Unit in ("mi" ,"mile"):
     distance = distance * 1.60934
     print(f"{distance} kilometers")
else:
     print(f"{Unit} was not valid")


