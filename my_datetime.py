import datetime

now = datetime.datetime.now()

print(now.year) #kuvab praeguse aasta
print(now.month) #kuvab praeguse kuu
print(now.day) #kuvab praeguse päeva
print(now.hour) #kuvab praeguse tunni

weekday = now.strftime("%a") #kuvab praeguse nädala päeva nime
print(weekday)