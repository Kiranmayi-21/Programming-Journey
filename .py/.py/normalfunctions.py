def temperature(c):
    f=1.8*c+32
    return f
#main program
tf=temperature(32)
print("Temp in F.heat=",tf)

tempconvert=lambda c: 1.8*c+32
print("temp in F.Heat=",tempconvert(112))
