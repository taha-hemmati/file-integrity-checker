def save_hash(x):
    name_hash = input("save for what name?").lower().strip()
    file2 = open("hashes.txt" , "a")
    file2.write(f"name : {name_hash}\n")
    file2.write(f"hash : {x}\n\n")
    file2.close()
    print("hash saved")