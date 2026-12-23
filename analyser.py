
LOG_FILE = "sample_logs/auth_sample.log"#variable to store the file name

try:#tries to open file with the given file name then runs the code
    with open(LOG_FILE) as f:
        lines = f.readlines()
        
        print("The log has",len(lines),"lines")

    for line in lines:#loops over each line and prints the username and IP if the line contains "Failed password"
        if "Failed password" in line:
            words = line.split()#splits the lines into words with positions
            Position = words.index("from")#stores the position of the word from
            Username = words[Position - 1]#username is one word before from
            Ip = words[Position + 1]#IP is one word after from
            print(Username, Ip)
        


except FileNotFoundError:#if the file isnt found the print statement below will execute
    print("could not find",LOG_FILE)
        
    


