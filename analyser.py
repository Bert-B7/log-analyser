
LOG_FILE = "sample_logs/auth_sample.log"#variable to store the file name

try:#tries to open file with the given file name then runs the code
    with open(LOG_FILE) as f:
        lines = f.readlines()
        
        print("The log has",len(lines),"lines")

    for line in lines:#loops over each line and prints the line if it contains "Failed password"
        
        if "Failed password" in line:
            words = line.split()
            Position = words.index("from")
            Username = words[Position - 1]
            Ip = words[Position + 1]
            print(Username, Ip)
        


except FileNotFoundError:#if the file isnt found the print statement below will execute
    print("could not find",LOG_FILE)
        
    


