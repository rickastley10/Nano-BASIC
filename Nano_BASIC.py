version="0.2.1"
#       Nano BASIC v0.2.1

line = 0
char = 0
file = open("main.nbs", "r").read()
script = []
text=""


while char < len(file):
    text=""
    while char < len(file) and file[char] != "\n":
        text += file[char]
        char += 1

    script.append(text)
    char += 1


variables = []      # var1 type, var1 name, var1 data, ...

def placevars():
    global variables, ext_data
    for i in range(1, len(variables), 3):                                  # <-- FIXED
        if "!" + variables[i] + "!" in ext_data:                           # <-- FIXED
            ext_data = ext_data.replace("!" + variables[i] + "!", variables[i + 1]) # <-- FIXED

while True:
    code = script[line]
    command = ""
    data = ""

    ext_data = ""
    ext_data2 = ""
    temp_int = 0
    temp_int2 = 0
    comp_1 = ""
    comp_2 = ""

    for i in range(len(code)):
        if code[i] == " ":
            break
        command += code[i]

    if command.lower() == "print":
        data = code.replace(command + " ", "")
        ext_data = data
        placevars()
        data = ext_data                                                    # <-- FIXED
        if "!nl" in data:
            data = data.replace("!nl", "")
            print(data)
        elif "!end=r" in data:
            data = data.replace("!end=r", "")
            print(data, end="\r")
        else:
            print(data, end="")
        ext_data = ""
        temp_int = 0

    elif code.startswith("input "):
        data=code.replace("input ", "")
        for x in range(1, len(variables), 3):
            if variables[x] == data:
                variables[x + 1] = input()
                break
                


    elif command.lower() == "int":
        data = code.replace(command + " ", "")
        for i in range(len(data)):
            if data[i] == " ":
                break
            ext_data += data[i]
        for x in range(1, len(variables), 3):
            if variables[x] == ext_data:
                temp_int2 = 1
                if ext_data != "" and ext_data != " ":
                    variables[x - 1] = "int"
                    variables[x] = ext_data
                    ext_data = ""
                    for i in range(len(data)):
                        if data[i] == "=":
                            temp_int = 1
                        elif temp_int == 1:
                            ext_data += data[i]
                    temp_int = 0
                    placevars()
                    variables[x + 1] = str(eval(ext_data))
                    ext_data = ""
                    temp_int2 = 0
                    break

        if temp_int2 == 0:
            ext_data = ""
            for i in range(len(data)):
                if data[i] == " ":
                    break
                ext_data += data[i]
            if ext_data != "" and ext_data != " ":
                variables.append("int")
                variables.append(ext_data)
                ext_data = ""
                for i in range(len(data)):
                    if data[i] == "=":
                        temp_int = 1
                    elif temp_int == 1:
                        ext_data += data[i]
                temp_int = 0
                placevars()


                variables.append(str(eval(ext_data)))
                ext_data = ""
            temp_int2 = 0
        temp_int2 = 0
        #print("DEBUG", str(variables))


    elif command.lower() == "str":
            data = code.replace(command + " ", "")
            for i in range(len(data)):
                if data[i] == " ":
                    break
                ext_data += data[i]
            for x in range(1, len(variables), 3):
                if variables[x] == ext_data:
                    temp_int2 = 1
                    if ext_data != "" and ext_data != " ":
                        variables[x - 1] = "str"
                        variables[x] = ext_data
                        ext_data = ""
                        for i in range(len(data)):
                            if data[i] == "=":
                                temp_int = 1
                            elif temp_int == 1:
                                ext_data += data[i]
                        temp_int = 0
                        if ext_data[0] == " ":
                            ext_data = ext_data[1:]                        # <-- FIXED (was [:1])
                        variables[x + 1] = str(ext_data)
                        ext_data = ""
                        temp_int2 = 0
                        break
    
            if temp_int2 == 0:
                ext_data = ""
                for i in range(len(data)):
                    if data[i] == " ":
                        break
                    ext_data += data[i]
                if ext_data != "" and ext_data != " ":
                    variables.append("str")
                    variables.append(ext_data)
                    ext_data = ""
                    for i in range(len(data)):
                        if data[i] == "=":
                            temp_int = 1
                        elif temp_int == 1:
                            ext_data += data[i]
                    temp_int = 0
                    placevars()
    
                    if ext_data[0] == " ":
                        ext_data = ext_data[1:]                            # <-- FIXED (was [:1])

                    variables.append(str(ext_data))
                    ext_data = ""
                temp_int2 = 0
            temp_int2 = 0
            #print("DEBUG", str(variables))

    elif code.startswith("goto "):
        ext_data = code[5:]
        for i in range(len(script)):
            if script[i] == ":"+ext_data:
                line=i-1
                break
        ext_data=""

    elif "if " in code:
        ext_data = code[3:]
        placevars()
        comp_1, comp_2 = ext_data.split("goto")
        comp_1 = comp_1.replace(" = ", " == ")
        if eval(comp_1) == True:
            ext_data2 = comp_2.replace(":", "").strip()
            for i in range(len(script)):
                if script[i].strip() == ":" + ext_data2:
                    line = i - 1
                    break
        ext_data = ""
        ext_data2 = ""
        temp_int = 0
        temp_int2 = 0


    elif code == "return 0;":
        quit()

    elif ";= " in code:
        pass


    elif code == "__version__":
        print("Nano BASIC v"+ version)



    line += 1
