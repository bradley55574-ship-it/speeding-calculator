time=float(input("Time from last tollbooth In minutes:"))
distance=12.34
hours=time/60
speed=distance/hours
over=speed-65
under=abs(speed-45)
print("Avarage speed:",round(speed),"MPH")
if speed>100:
    print("Reckless driving flag:",round(over),"MPH over")
    print("Fine owed:",round(over*10),"$")
    print("Put a warrant out for arrest of driver")
elif speed>65:
    print("Speeding flag:",round(over),"MPH over")
    print("Fine owed:",round(over*10),"$")
elif speed>=45:
    print("Legal driver")
elif speed<45:
    print("Slow driver",round((abs(under))),"MPH under")
    print("Fine owed:",round(under*10),"$")
