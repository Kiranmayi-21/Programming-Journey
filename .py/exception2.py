import sys
try:
    1/0
except:
    print("Error info: ", sys.exc_info())
    print("Error type: ", sys.exc_info()[0])
    print("Error message:",sys.exc_info()[1])
    print("Error line:",sys.exc_info()[2].tb_lineno)
     
