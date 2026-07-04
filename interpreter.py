import sys

stream = ""
with open("human.hm", "r") as f:
    stream = f.read().split("\n")

variables = {}
functions = {}
readData = {
    "skipLine": False,
    "learnMethod": ""
}

def parseSay(commandArgs:list[str], index:int, variables:dict):
    if len(commandArgs) == 2:
        if commandArgs[1][0] == '"' and commandArgs[1][-1] == '"':
            print(commandArgs[1].replace("_", " ").replace('"', ""))
        else:
            try:
                if variables[commandArgs[1]][0] == "WORD":
                    print(variables[commandArgs[1]][1].replace("_", " "))

                else:
                    print(f"TYPE ERROR: {commandArgs[1]} isn't a word, line {index + 1}")
                    sys.exit()
            
            except:
                print(f"SYNTAX ERROR: Variable {commandArgs[1]} doesn't exist, line {index + 1}")
                sys.exit()
            
    else:
        print(f"ARGUMENT ERROR: SAY requires 2 arguments, line {index + 1}")
        sys.exit()

    return variables

def parseThing(commandArgs:list[str], index:int, variables:dict):
    match commandArgs[2]:
        case "IS":
            if len(commandArgs) == 5:
                match commandArgs[3]:
                    case "WORD":
                        if commandArgs[4][0] == '"' and commandArgs[4][-1] == '"':
                            variables[commandArgs[1]] = ["WORD", commandArgs[4].replace('"', "")]
                        else:
                            print(f"VALUE ERROR: {commandArgs[4]} isn't a word, line {index + 1}")
                            sys.exit()

                    case "NUMBER":
                        try:
                            variables[commandArgs[1]] = ["NUMBER", int(commandArgs[4])]
                        except ValueError:
                            print(f"VALUE ERROR: {commandArgs[4]} isn't a number, line {index + 1}")
                            sys.exit()

                    case _:
                        print(f"TYPE ERROR: {commandArgs[3]} type not known, line {index + 1}")
                        sys.exit()
            
            else:
                print(f"ARGUMENT ERROR: THING _ IS Requires 5 Arguments, line {index + 1}")
                sys.exit()

        case "ADD":
            if len(commandArgs) == 4:
                try:
                    match variables[commandArgs[1]][0]:
                        case "NUMBER":
                            if variables.keys().__contains__(commandArgs[3]):
                                if variables[commandArgs[3]][0] == "NUMBER":
                                    variables[commandArgs[1]][1] += variables[commandArgs[3]][1]
                            else:
                                variables[commandArgs[1]][1] += int(commandArgs[3])

                        case "WORD":
                            if commandArgs[3][0] == '"' and commandArgs[3][-1] == '"':
                                variables[commandArgs[1]][1] += commandArgs[3].replace('"', "")

                            else:
                                if variables[commandArgs[3]][0] == "WORD":
                                    variables[commandArgs[1]][1] += variables[commandArgs[3]][1]
                                
                                else:
                                    print(f"ADDING ERROR: Cannot add non-word to word, line {index + 1}")
                                    sys.exit()
                
                except:
                    print(f"ERROR: Something has gone wrong with variable {commandArgs[1]}, line {index + 1}")
                    sys.exit()

            else:
                print(f"ARGUMENT ERROR: THING _ ADD Requires 4 arguments, line {index + 1}")
                sys.exit()
        
        case "CAST":
            if len(commandArgs) == 4:
                try:
                    if commandArgs[3] in ["NUMBER", "WORD"]:
                        if commandArgs[3] == "NUMBER":
                            variables[commandArgs[1]][1] = int(variables[commandArgs[1]][1])
                        elif commandArgs[3] == "WORD":
                            variables[commandArgs[1]][1] = str(variables[commandArgs[1]][1])
                        variables[commandArgs[1]][0] = commandArgs[3]
                except:
                    print(f"ERROR: Something went wrong with variable {commandArgs[1]}, line {index + 1}")
                    sys.exit()
            
            else:
                print(f"ARGUMENT ERROR: THING _ CAST Requires 4 arguments, line {index + 1}")
                sys.exit()

    return variables

def parseAction(commandArgs:list[str], index:int, variables:dict, functions:dict, readData:dict):
    if len(commandArgs) != 3:
        print(f"ARGUMENT ERROR: ACTION only takes 3 arguments, line {index + 1}")
        sys.exit()
        
    match commandArgs[2]:
        case "LEARN":
            if functions.keys().__contains__(commandArgs[1]):
                print(f"ACTION ERROR: Action {commandArgs[1]} already exists")
                sys.exit()

            else:
                readData["skipLine"] = True
                readData["learnMethod"] = commandArgs[1]
                functions[readData["learnMethod"]] = []

        case "DO":
            try:
                for fLine in functions[commandArgs[1]]:
                    fLine = str(fLine).split(" ")
                    variables, readData = parseLine(fLine, index, variables, readData, functions)
            
            except:
                print(f"FUNCTION ERROR: Something went wrong, line {index + 1}")
                sys.exit()

    return variables, functions, readData

def parseLine(commandArgs:list[str], index:int, variables:dict, readData:dict, functions):
    match commandArgs[0]:
        case "SAY":
            variables = parseSay(commandArgs, index, variables)

        case "THING":
            variables = parseThing(commandArgs, index, variables)

        case "ACTION":
            variables, functions, readData = parseAction(commandArgs, index, variables, functions, readData)

    return variables, readData

for index, line in enumerate(stream):
    commandArgs = line

    if readData["skipLine"]:
        if commandArgs == "END":
            readData["skipLine"] = False
            readData["learnMethod"] = ""
        
        else:
            functions[readData["learnMethod"]].append(commandArgs)

    else:
        commandArgs = commandArgs.split(" ")
        variables, readData = parseLine(commandArgs, index, variables, readData, functions)