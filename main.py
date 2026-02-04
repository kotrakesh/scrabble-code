import csv
import random
#from numpy.random import choice
class Scrabble:
    def __init__(self):
        self.points_char = {}
        self.freq_char = {}
     
    def pickTiles(self,tiles:int=7):
        #pick 7based freq
        with open("tiles.csv",newline='') as csvfile:
            sreader=csv.reader(csvfile,delimiter=',',quotechar=None)
            all_chars=[]
            freq_val={}
            bag_list=[]
            i = 0
            for row in sreader:
                j = 0   
                for el in row:
                    if(i == 0):
                        if(j > 0):
                            freq_val[j]=el 
                    else:
                        if(j == 0):
                            currPoints=el  
                        if(j > 0):
                            if(el!=""):
                                chars = el.split(" ")
                                for char in chars:
                                    if(char!=" "):
                                        self.freq_char[char]=int(freq_val[j])
                                        bag_list.extend([char]*int(freq_val[j]))
                                        self.points_char[char]=int(currPoints)
                                        all_chars.append(char)
                    j += 1
                i += 1
            #print(freqVal)
            #print(freqChar)   
            #print(pointsChar)
            #get_random_tiles(freqChar)
            #retVal= choice(allChars,tiles,freqChar)# doest work takes it as pobabiylity insted of occurances
            random_chars = random.sample(bag_list,tiles)
            ret_val = {}# random tiles with points val
            for char in random_chars:
                ret_val[char]=self.points_char[char]    
            return ret_val 

    def getBestWord(self,chars:dict):
            
        print(chars)

og = Scrabble()
tiles= og.pickTiles()
og.getBestWord(tiles)
   