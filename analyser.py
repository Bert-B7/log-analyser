
LOG_FILE = "sample_logs/auth_sample.log"#variable to store the file name

try:#tries to open file with the given file name then runs the code
    with open(LOG_FILE) as f:
        lines = f.readlines()
    
    counts = {}
    user_counts = {}
    
    for line in lines:#loops over each line and prints the username and IP if the line contains "Failed password"
        if "Failed password" in line:
            words = line.split()#splits the lines into words with positions
            Position = words.index("from")#stores the position of the word from
            Username = words[Position - 1]#username is one word before from
            if Username in user_counts:
                user_counts[Username] = user_counts[Username] + 1
            else:
                user_counts[Username] = 1
                
            Ip = words[Position + 1]#IP is one word after from
            
            if Ip in counts:
                    counts[Ip] = counts[Ip] + 1

            else:
                    counts[Ip] = 1
    for ip, total in counts.items():
        print(ip, "failed", total, "times")

    for name, attempts in user_counts.items():
        print( name, "had", attempts, "attempted logins")


 
            
        


except FileNotFoundError:#if the file isnt found the print statement below will execute
    print("could not find",LOG_FILE)
        
    


