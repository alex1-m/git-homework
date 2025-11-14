def ammount(str):
     string = str.replace(" ", "")
     ammounts = {}
     for i in string:
        if i in ammounts:
            ammounts[i] += 1
        else:
            ammounts[i] = 1
     return ammounts