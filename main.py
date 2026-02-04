import csv
import random
#from numpy.random import choice
def pick_tiles(tiles:int=7):
    #pick 7based freq
    with open("tiles.csv",newline='') as csvfile:
        sreader=csv.reader(csvfile,delimiter=',',quotechar=None)
        freqChar={} #"c":4
        pointsChar={} #"c":
        allChars=[]
        freqVal={}
        bagList=[]
        i = 0
        for row in sreader:
            j = 0   
            for el in row:
                if(i == 0):
                    if(j > 0):
                        freqVal[j]=el 
                else:
                    if(j == 0):
                        currPoints=el  
                    if(j > 0):
                        if(el!=""):
                            chars = el.split(" ")
                            for char in chars:
                                if(char!=" "):
                                    freqChar[char]=int(freqVal[j])
                                    bagList.extend([char]*int(freqVal[j]))
                                    pointsChar[char]=int(currPoints)
                                    allChars.append(char)
                j += 1
            i += 1
        print(freqVal)
        print(freqChar)   
        print(pointsChar)
        #get_random_tiles(freqChar)
        #retVal= choice(allChars,tiles,freqChar)# doest work takes it as pobabiylity insted of occurances
        retVal = random.sample(bagList,tiles)
        print(retVal) 

def get_valid_words(chars:list):
    
    pass

pick_tiles()