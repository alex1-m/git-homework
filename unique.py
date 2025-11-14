def unique(str):
    string = str.replace(" ", "")
    for i in string:
        if string.count(i)>1:
            return False
    return True