"""
Project for mom, started 11/14/2026
Note app core code

update 12/22
Added favorite code functionality to backend, still need to finish front end and integrate fully

update 12/18/2026
Can read and write notes with commas, need to made basic app front end next

update 11/15/2026
Runs when functions placed in code, fixed many issues, added txt file storage and reading, including after saveNote
Next step is desiging app and finding good way to input data (in app), first idea is to run saveNote function when a note is finished saving.
After basic app is made, add way to edit notes.

update 11/14/2026
does not run (intentional), uses codes for testing shorter than those needed to index required values
next step is use text files to save and read data, then start designing app
--When designing app, find good way to input data


All data referenced by 6 digit string in following format:
note number (Based on which note is being added on to or created), Additional note number (ex: note zero, note one ect.)
Ex:
first update made in 12th note 001200, updates start at index 0, notes start at index 1

All additional notes relating to the same note share the same initial date, use the daily note number according to the day, 
and increase the additional note number by 1
Ex:
Input on 01/23/2027 adding to the previously created note would be 012320270001, still indexing at 0

Important limitations made by this program, max 10000 individual notes with 100 additional notes added on to each, could change later
"""
Codes = ['111111', '132211', '121211', '123111'] #Codes for each restraunt kept as strings
Cutoff = 10 #minimum number of returns before checking notes
Max = int(30) #maximum number of returns before checking stops
nameDict = {'1111':'3', '1322':'4', '1212':'2', '1231':'1'} #second section, each code sharing a name has same number
nameLenDict = {'3':'1', '4':'23', '2':'3', '1':'5'} #count of notes for each name, 'name':"count"
dateDict = {'111111':'01/01/2001','132211':'01/26/2006','121211':'04/01/2004','123111':'12/17/2026'}#date that note was first made (replaces longer code system)
descDict = {'111111':'abc,de', '132211':'ef,ghi','121211':'ijkl,m','123111':'m,nopq'} #body of notes or a 'description' of note
locDict = {'111111':'C,O', '132211':'D,enver', '121211':'I,L', '123111':'Chic,ago'} #location, may not be mandatory for all notes
favLst = ['111111']
Modlst = ["000000", "000001"]
"""
Complete list of operator codes, these cannot be input as notes but can still come up in searches*
*(will be changed be creating mod list sorting system when results are displayed)*
"000000" Code for no more results found
"000001" Code for max limit reached, can be shown to search for more results
"""
"""
Definitions for findNote function
short: type of search, 1 = date, 2 = title, 3 = description, 4 = location, start with 1 for all searches
search: object being searched for, could be a name, date, description, or adress*(still needs to be made)
com: combined list of all searches
long: adjusts the max size of list, default number is 1, +1 for each search
"""
def findNote(short,search,com,long):
    if (short < 1) or (type(short) != int):
        short = 1
    if (long < 1) or (type(long) != int):
        long = 1
    search = str(search).lower().strip()
    long = int(long)
    if (long != 1) & (len(com) > Max * long):
        com.remove(Modlst[1])
    if short == 1:
        for i in Codes:
            if i not in com:
                if search in i:
                    com.append(i)
                    if len(com) > (Max * long):
                        com.append(Modlst[1])
                        break
        if len(com) < Cutoff:
            com = findNote(2,search,com,long)
            if len(com) < Cutoff:
                com.append(Modlst[0])
        return com
    elif short == 2:
        for i in Codes:
            if i not in com:
                if search in nameDict[i[:4]].lower().strip():
                    com.append(i);
                    if len(com) > (Max * long):
                        com.append(Modlst[1])
                        break
        if len(com) < Cutoff:
            com = findNote(3,search,com,long)
        return com
    elif short == 3:
        for i in Codes:
            if i not in com:
                if search in descDict[i].lower().strip():
                    com.append(i);
                    if len(com) > (Max * long):
                        com.append(Modlst[1])
                        break
        if len(com) < Cutoff:
            com = findNote(4,search,com,long)
        return com
    elif short == 4:
        for i in Codes:
            if i not in com:
                if search in locDict[i].lower().strip():
                    com.append(i);
                    if len(com) > (Max * long):
                        com.append(Modlst[1])
                        break
        return com

"""
Definitions for saveNote function
date: date note is being made (or made about) currently being kept as a string (day,month,year, 11142026)
name: name of note, will be used to check for already existing notes
"""
def saveNote(date,name,Location,description):
    if name in nameDict:
        num1 = nameDict[name]
        num2 = str(int(nameLenDict[name]))
        nameLenDict[name] = str(int(nameLenDict[name]) + 1)
    else:
        if len(nameDict) >= 9:
            if len(nameDict) >= 99:
                if len(nameDict) >= 999:
                    num1 = str(len(nameDict) + 1)
                else:
                    num1 = '0' + str(len(nameDict) + 1)
            else:
                num1 = '00' + str(len(nameDict) + 1)
        else:
            num1 = "000" +str(len(nameDict) + 1)
        num2 = "00"
        nameDict[num1] = str(name)
        nameLenDict[str(name)] = "01"
    codeToAdd = str(str(date)+num1+num2)
    Codes.append(codeToAdd)
    locDict[str(codeToAdd)] = str(Location)
    descDict[str(codeToAdd)] = str(description)
    #storeAll()


""""
Important info for storeAll (and recAll)
Order being stored:
Codes, dateDict, nameDict, nameLenDict, descDict, locDict
important values not needing to be stored (at this time)
Cutoff, Max, Modlst
"""

def storeAll():
    with open('notes.txt', 'w') as file:
        file.write(str(Codes)+"\n")
        nameToStore = {}
        for key,value in nameDict.items():
            value = str(value).replace(',','|')

            nameToStore[key] = value
        file.write(str(nameToStore)+"\n")
        file.write(str(nameLenDict)+"\n")
        descToStore = {}
        for key,value1 in descDict.items():
            value1 = str(value1).replace(',','|')
            descToStore[key] = value1
        file.write(str(descToStore)+"\n")
        locToStore = {}
        for key, value2 in locDict.items():
            value2 = str(value2).replace(',','|')
            locToStore[key] = value2
        file.write(str(locToStore)+('\n'))
        file.write(str(favLst))
        #recAll()


def recAll():
    global locDict
    global dateDict
    global nameDict
    global nameLenDict
    global descDict
    global Codes
    global favLst
    with open('notes.txt', 'r')as file:
        read = file.readlines()
        made = []
        for k in range(len(read)):
            line = read[k]
            if (k == 0) or (k == len(read)-1):
                line = line.strip('\n')
                create = line.split(',')
                for i in range(len(create)):
                    create[i] = create[i].strip(']')
                    create[i] = create[i][2:-1]
            else:
                create = {}
                line = line.split(",")
                for i in range(len(line)):
                    line[i] = line[i].strip("\n")
                    line[i] = line[i].split(":")
                for i in range(len(line)):
                    for j in range(len(line[i])):
                        line[i][j] = line[i][j].strip("}")
                        line[i][j] = line[i][j][2:-1]
                    create[line[i][0]] = line[i][1]
            made.append(create)
        Codes = made[0]
        nameDict = made[1]
        for key,value in nameDict.items():
            value = value.replace("|",",")
            nameDict[key] = value
        nameLenDict = made[2]
        descDict = made[3]
        for key,value in descDict.items():
            value = value.replace("|",",")
            descDict[key] = value
        locDict = made[4]
        for key,value in locDict.items():
            value = value.replace("|",",")
            locDict[key] = value
        favLst = made[5]

def recieveData(codeInput, descInput, dateInput, locInput, nameInput, nameLenInput, favInput):
    global Codes
    global descDict
    global dateDict
    global locDict
    global nameDict
    global nameLenDict
    global favLst
    Codes = codeInput
    descDict = descInput
    dateDict = dateInput
    locDict = locInput
    nameDict = nameInput
    nameLenDict = nameLenInput
    favLst = favInput

def getFew(depth):    
    #recAll()
    if (len(favLst) != 0):
        if(favLst[0] != ''):
            found = favLst
    else:
        found = []
    i = 1
    while ((len(found) < Cutoff * depth) & (i <= len(Codes))):
        if (Codes[-i] not in found):
            found.append(Codes[-i])
        i += 1
    if (len(found) < Cutoff * depth):
        found.append(Modlst[0])
    else:
        found.append(Modlst[1])
    return found


def getNames(codesIn):
    out = []
    for i in codesIn:
        out.append(nameDict[str(i)[:4]])
    return out

def getNameLen(codesIn):
    out=[]
    for i in codesIn:
        out.append(nameLenDict[str(i)])
    return out

def getDesc(codesIn):
    out = []
    for i in codesIn:
        out.append(descDict[str(i)])
    return out

def getDate(codesIn):
    out = []
    for i in codesIn:
        out.append(dateDict[str(i)])
    return out

def getLoc(codesIn):
    out = []
    for i in codesIn:
        out.append(locDict[str(i)])
    return out

def getCodes():
    return Codes

def getFavList():
    return favLst