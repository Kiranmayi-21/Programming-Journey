has_license = True
has_car = False
age = 22
# Can legally drive if they are over 18 AND have a license
can_drive = age > 18 and has_license
print(can_drive) # True
# Can get a ride if they have a car OR a friend has a car
has_friend_with_car = True
can_get_ride = has_car or has_friend_with_car
print(can_get_ride) # True
# Is not eligible for a student discount if they are NOT under 26
is_student = not(age >= 26)
print(is_student) # True (because 22 is NOT >= 26)

