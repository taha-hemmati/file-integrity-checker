def serch():
    found = False
    user_serch = input("whats hash name? : ").lower().strip()
    file = open("hashes.txt" , "r")
    for line in file:
        if user_serch in line:
            sh = file.readline()
            found = True
            print(sh)
  
    if found == False:
        print("you havent saved anything under this name!")   
    
    return sh
