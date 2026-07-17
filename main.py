from modules import hash_manager , save_hash , show_hash ,sherch ,camparison

import time 

def main():
    file_path = input("enter your addres : ")
    file = open (file_path , "rb")
    file_read = file.read()
    player_hash = hash_manager.generate_hash(file_read)
    file.close()
    print(player_hash)
    return player_hash
    

    

print("====file integrity====")
print("""1 - make hash 
2 - show hashes
3 - chek your hash 
4 - sherch hash
5 - exit""")


while True:
    try:    
        player_choice = int(input("enter your desird number : "))
    
        if player_choice == 1:
           player_hash = main()
           save_hash.save_hash(player_hash)
        elif player_choice == 2:
            txt = show_hash.show_hash()
            if not txt.strip():
                print("you dont have any saved hash!")
            else:
                print(txt)
        elif player_choice == 3:
            sh = sherch.serch()
            new_sh = sh.split(":")[1].strip()
            print("new hash : ")
            player_hash = main()
            camparison.camparison(player_hash , new_sh)
        elif player_choice == 4:
            sherch.serch()
        elif player_choice == 5:
            print("Exiting...")
            time.sleep(1)
            break
        else:
            print("your number is wrong!!")
    except:
        print("Enter a number!")

exit()
                    



        



    
    
    