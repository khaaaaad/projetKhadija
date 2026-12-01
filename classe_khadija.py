#classe de khadija: Data(), Fishing(), savingSystem(), csv files + folder for assetz, stats()
import pandas as pd
import random
import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from PIL import Image  # cest une librairie qui manipule les images png, jpg etc
from classes_Émilie import Timer # pas la meme chose que timer
import pygame as pg
import time

class Data():
    def __init__(self,file):
        self.file = str(file) #file lien/nom
        self.dataFrame = self.readFile() # cest le dataframe soit le tableau en version pandas

        if self.dataFrame is not None:
            #print(self.dataFrame)
            self.fishEncyclopedia = self.initFishDict() # executer direct apres init + cest un dictionnaire
            self.trash = self.initTrashList() #cest un dictionnaire
            
        
    def readFile(self): #transporter le csv à un dataFrame
        try:
            df = pd.read_csv(self.file, delimiter = ';')
            df = pd.DataFrame(df) #conversion au dataframe/ tableau plus beau
        except Exception as e:
            print(e)
            return None
                    
        return df
    
    def initFishDict(self): # initialiser la liste du poisson item
        fishDict = {}
        for i in range(len(self.dataFrame)):
            if self.dataFrame.at[i,"isFish"] == True: #seulement les poissons
                name = self.dataFrame.iloc[i, 0]
                value = self.dataFrame.iloc[i, 1:].to_dict() # dict dans un dict
                fishDict[name] = value # exemple: poisson rouge : weight: 23 size: 4 etcetc il n ya pas le nom du poisson dans le dict, lmk si cela pose des problemes
                '''
                exemple: poissondict:
                clownfish: 
                {'weight': 23, 'size': 4, 'rarity': 2, 'isFish': True} <- dictionnaire 
                '''
        return fishDict

    def initTrashList(self):
        trashDict = {}
        for i in range(len(self.dataFrame)):
            if self.dataFrame.at[i,"isFish"] == False: #seulement les dechets
                name = self.dataFrame.iloc[i, 0]
                value = self.dataFrame.iloc[i, 1:].to_dict() # dict dans un dict
                trashDict[name] = value 
        return trashDict



    #les getters si jamais
    #aussi si vous voulez des setters lmk!!
    def getFishEncyclopedia(self):
        return self.fishEncyclopedia # retourne un dictionnaire le gros truc
    
    def getTrash(self):
        return self.trash # retourne un dictionnaire le gros truc
    def getFishNameList(self):
        fishNames = [name for name in self.fishEncyclopedia.keys()]
        return fishNames #retourne la liste de tous les noms des poisssons
    def getTrashNameList(self):
        trashNames = [name for name in self.trash.keys()]
        return trashNames #retourne la liste de tous les noms des déchets
    def getAllNamesList(self):
            all = []
            all.extend(self.getTrashNameList())
            all.extend(self.getFishNameList())
            return all # retourne tous les noms des objets
    def getFishAllStatsList(self): #tres specifique:elle prend les stats du dict et les met dans une list exemple de l'affichage list(1,23,hello,1212)
        fishStats = [value for dictio in self.fishEncyclopedia.values() for value in dictio.values()] # rentre dans le premier dict, et puis dans le deuxiemeet extrait les stats du dict 2
        return fishStats # retourne TOUS les valeurs et les mets dans une liste
    def getFishSpecificStatsList(self, name): #tres specifique: au lieu de retourner les valeurs du poisson dans un dict, elle le fait liste style
       valueDict = self.fishEncyclopedia[name] #retourne le dictionnaire des stats du poisson
       fishNameStats = [value for value in valueDict.values()]
       return fishNameStats
    def getFishSpecific(self, name):
        return self.fishEncyclopedia[name] # retourne les stats du poissons (dans un dictionnaire)
    def getTrashSpecific(self,name):
        return self.trash[name] #retourne les stats du dechets dans un dictionnaire

class DataAds():
    def __init__(self,file):
        self.file = str(file) #file lien/nom
        self.dataFrame = self.readFile() # cest le dataframe soit le tableau en version pandas
    
        if self.dataFrame is not None:
            #print(self.dataFrame) test1
            self.adLibraryPermanent, self.adLibraryFickle = self.adLibrary() # executer direct apres init + cest un dictionnaire
            #print(self.adLibraryPermanent) test2

    def readFile(self): #transporter le csv à un dataFrame
            try:
                df = pd.read_csv(self.file, delimiter = ';')
                df = pd.DataFrame(df) #conversion au dataframe/ tableau plus beau
            except Exception as e:
                print(e)
                return None
                        
            return df 
    def adLibrary(self): # initialiser le dictionnaire des publicités
            adDictPermanent = {}
            adDictFickle = {}
            for i in range(len(self.dataFrame)):
                if self.dataFrame.at[i,"permanent"] == True: #seulement les permanents
                    name = self.dataFrame.iloc[i, 0]
                    value = self.dataFrame.iloc[i, 1:].to_dict() # dict dans un dict
                    adDictPermanent[name] = value # exemple: poisson rouge : weight: 23 size: 4 etcetc il n ya pas le nom du poisson dans le dict, lmk si cela pose des problemes
                else:
                    name = self.dataFrame.iloc[i, 0]
                    value = self.dataFrame.iloc[i, 1:].to_dict() # dict dans un dict
                    adDictFickle[name] = value # exemple: poisson rouge : weight: 23 size: 4 etcetc il n ya pas le nom du poisson dans le dict, lmk si cela pose des problemes
                                   
            return adDictPermanent, adDictFickle
    
    def getAdLibraryPermanent(self):
        return self.adLibraryPermanent # retourne un dictionnaire le gros truc
    def getAdLibraryFickle(self):
        return self.adLibraryFickle
    def getAdNameListP(self): # liste des noms des pubs permanentes
            ads = [name for name in self.adLibraryPermanent.keys()]
            return ads
    def getAdNameListF(self): # liste des noms des pubs 
                ads = [name for name in self.adLibraryFickle.keys()]
                return ads
    def getAllNamesList(self):
                all = []
                all.extend(self.getAdNameListP())
                all.extend(self.getAdNameListF())
                return all
    def getAdSpecificStatsListP(self, name): 
           valueDict = self.adLibraryPermanent[name] 
           AdStats = [value for value in valueDict.values()]
           return AdStats
    def getAdSpecificStatsListF(self, name): 
            valueDict = self.adLibraryFickle[name] 
            AdStats = [value for value in valueDict.values()]
            return AdStats 
    def getAdSpecificP(self, name):
            return self.adLibraryPermanent[name]
    def getAdSpecificF(self, name):
                return self.adLibraryFickle[name]
class SavingSystem():
    def __init__(self, user,file,data):
        
     # à revoir faut mettre tous les attributs to save! (for loading/ pour chaque partie)
        #on save ca pour la premiere fois
        self.inventory = user.getUserInventory()
        self.username = user.getUserName()
        self.level = user.getUserLevel()
        self.playedBefore = False
        self.file = file
        self.user = user
        self.data = data
        
        
        #on a besoin de getters et setters:
        # getters so we can be able to read the info after
    def getInv(self):
        return self.inventory
    def getUsername(self):
        return self.username
    def getLevel(self):
        return self.level
    def getPlayedBefore(self):
        return self.playedBefore
    
        # setters so we can be able to save stuff
    
    def setInv(self,newInventory):
        self.inventory = newInventory
        self.user.setUserInventory(self.inventory)
    def setUsername(self, newUsername):
        self.username = newUsername
        self.user.setUserName(self.username)
    def setLevel(self, newLevel):
        self.level = newLevel
        self.user.setUserLevel(self.level)
    def setPlayedBefore(self,status):
        self.playedBefore = status

    def loadingFromCsv(self, file):
            from classes_Émilie import Catch
            try:
                df = pd.read_csv(file)
            except Exception as e:
                print(e)
                return

            tempInv = []
            for i in range(len(df)):
                # si c'était une partie avec 0 catch
                if df.loc[i, "Name"] == "None":
                    continue

                catchTemp = Catch(self.data)
                catchTemp.setName(df.loc[i,"Name"])
                catchTemp.setWeight(float(df.loc[i,"Weight"]))
                catchTemp.setSize(float(df.loc[i,"Size"]))
                catchTemp.setIsFish(bool(df.loc[i,"IsFish"]))
                catchTemp.setDescription(df.loc[i,"Description"])
                catchTemp.setRarity(df.loc[i,"Rarity"])
                catchTemp.setTimeFishing(df.loc[i,"TimeFishing"])
                tempInv.append(catchTemp)

            self.inventory = tempInv      
            self.user.setUserInventory(self.inventory)
            
            # met à jour les compteurs de poissons et déchets
            nb_fish = sum(1 for item in tempInv if item.isFish)
            self.user.setUserNbFish(nb_fish)
            self.user.setUserNbTrash(len(tempInv) - nb_fish)
            if hasattr(self.user, 'setUserNbCatsh'):
                self.user.setUserNbCatsh(len(tempInv))

            #nom et niveau
            if len(df) > 0:
                self.username = str(df.loc[0,"Username"])
                self.level = int(df.loc[0,"Level"])
                self.playedBefore = df.loc[0,"Status"]
                self.user.setUserName(self.username)
                self.user.setUserLevel(self.level)

            return 'chargement du fichier'

    def savingToFile(self):
    # si l'inventaire est vide, ligne placeholder pour garder le nom et le niveau
        if len(self.getInv()) == 0:
            data = {
                "Name" : ["None"],
                "Weight" : [0.0],
                "Size" : [0.0],
                "IsFish" : [False],
                "Description" : ["None"],
                "Rarity" : ["None"],
                "TimeFishing" : [0],
                "Username" : [self.getUsername()],
                "Level" : [self.getLevel()],
                "Status" : [self.getPlayedBefore()]
            }
        else:
            data = {
                "Name" : [i.getName() for i in self.getInv()],
                "Weight" : [i.getWeight() for i in self.getInv()],
                "Size" : [i.getSize() for i in self.getInv()],
                "IsFish" : [i.getIsFish() for i in self.getInv()],
                "Description" : [i.getDescription() for i in self.getInv()],
                "Rarity" : [i.getRarity() for i in self.getInv()],
                "TimeFishing" : [i.getTimeFishing() for i in self.getInv()],
                "Username" : [self.getUsername()] * len(self.getInv()),
                "Level" : [self.getLevel()] * len(self.getInv()),
                "Status" : [self.getPlayedBefore()] * len(self.getInv())
            }

        df = pd.DataFrame(data)
        df.to_csv(self.file, index = False)
        return 'sauvegardement du fichier'

                
class StatsPlot(ctk.CTkFrame):
    
    def __init__(self,master,user,x,y):
        super().__init__(master)
        self.fishCollected, self.trashCollected = self.filtrate(user)
        self.all = len(user.getUserInventory())
        self.canvas = self.ploting(x,y)

    def filtrate(self,user):
        inventory = user.getUserInventory()
        trash = 0 
        fish = 0
        for item in inventory:
            if item.getIsFish(): #redo the getters
                fish += 1
            else:
                trash += 1 
        return fish, trash

    def ploting(self,x,y):
        fishPercentage = (self.fishCollected / self.all) * 100
        trashPercentage = (self.trashCollected / self.all) * 100
        values = [fishPercentage,trashPercentage]
        names = ["Nombre de poissons déja péché", "Nombre d'ordures déja péché"]

        figure = Figure(figsize = (x,y), dpi = 100) #dpi cest la resolution et figsize cest la taille, figure is the blank space where the graph will be drawn
        subplot = figure.add_subplot(111) #notre graph, add tells it to add space in the canvas for the plot, 111 its to say take the whole space
    
        subplot.pie(values, labels=names, autopct = "%1.0f%%")
        subplot.set_title("Progrès de l'utilisateur")
        canvas = FigureCanvasTkAgg(figure, master = self)
        canvas.draw() #connects the empty space with the graph
        return canvas
        
    def getGraph(self):
        return self.canvas
    def placeGraph(self,x,y):
        self.canvas.get_tk_widget().pack(padx= x, pady= y)
        
    '''
    cette classe va stocker les stats et en tirer de lobjet user. ainsi, elle gère la création du graphique
    nb of fish collected
    graph: circle to compare nb of fish and trash collected
    
    '''
class Fishing(ctk.CTkFrame):
    def __init__(self,master,catch):
        super().__init__(master)
        '''
        one def for the attendez, one for the click one for the finish
        '''
        
        self.catch = catch # needs to be randomised before so you do fish(random choice of fish)
        self.clicks = None
        self.timerPassed= Timer(self.master,self.catch.getTimeFishing())
        self.timerPassed.updatetimerWithoutPrint()
        self.timer = None
        self.win = False
        self.fishingActive = False
        #updates the clicks and timer and prepares for stage 2 
        self.waiting()
        #stage 2 and forth will have to be manually done

    def waiting(self):
         # it defines the clicks and timer if the first timer finished
        if self.timerPassed.getIsFinished():
            self.clicks = self.catch.getNbClicks()
            self.timer = Timer(self.master,self.catch.getTimeWaiting())
            self.fishingActive = True
        else: # if the first timer didnt finish it wait a bit and redo the waiting function
            self.master.after(20,self.waiting)

    def reducingClicks(self):
        if self.fishingActive and self.clicks is not None:
            self.clicks = self.clicks - 1
        
    def checkFinalStatus(self):
        if self.timer.getIsFinished() == False and self.clicks == 0 and self.fishingActive:
            return True
        if self.timer.getIsFinished() == True and self.clicks != 0 and self.fishingActive:
            return False

    #getters
    def getNbClicks(self):
        return self.clicks
    def getTimer(self):
        return self.timer
    def getWinStatus(self):
        return self.win
    def getCatch(self):
        return self.catch
    def getTimePassedFirstStage(self):
        return self.timerPassed

#setter
    def setWinStatus(self, status):
        self.win = status
        
class ImageConfig():
    def __init__(self,fileLight,fileDark,x,y):
        
        temp = self.readFile(fileLight,fileDark)
        if temp is not None:
            self.fileLight,self.fileDark = temp
            self.x = x
            self.y = y
            self.myImg = self.createImage()

    def readFile(self,file1, file2): 
        try:
           Image.open(file1)
           Image.open(file2)
        except Exception as e:
            print(e)
            return None
                        
        return file1,file2
    def createImage(self):
        img = ctk.CTkImage(light_image=Image.open(self.fileLight),dark_image=Image.open(self.fileDark),size=(self.x,self.y))
        return img
    def getImage(self):
        return self.myImg

class GifImage(ctk.CTkFrame): #OPTIONELLE A REVOIR ET TESTER SI CA FONCTIONNE
    def __init__(self,master, file, x, y, width, height, wait):
        super().__init__(master)
        if self.checkFile(file) != None:
            self.file = file # cest comme si jai fait au fond self.file= file
            self.x = x
            self.y = y 
            self.width = width
            self.height = height
            self.wait = wait
            self.showAnimation()
        

    def checkFile(self,file): #avant meme de commencer on check si l'image n'a pas de probleme
        try:
            Image.open(file)
        except Exception as e:
            print(e)
            return None
        return file
    
    def showAnimation(self):
        openImg = Image.open(self.file)
        self.showAnim = None
        frames = openImg.n_frames #n_frames indique le nb d'image qui se trouve dans ce gif
        img = []

        for i in range(frames):
            openImg.seek(i)
            img.append(ctk.CTkImage(light_image= openImg.copy(), size=(self.width, self.height)))
        gifLabel = ctk.CTkLabel(self.master, text = "",width = self.width, height = self.height) # on revient avec ctk pour que ca soit compatible
        gifLabel.pack(padx = self.x, pady = self.y) # ou le placer
                 
        def animation(count):
            newImg = img[count] # on commence avec ce frame precis
            gifLabel.configure(image = newImg) # on prend le label et on le transforme en img
            count += 1 # prochaine img

            if count == frames: # si on arrive a la fin
                count = 0 # on reset le compte pour qu'on puisse loop apres
            self.showAnim = self.master.after(self.wait, lambda: animation(count) ) # on attend self.wait de seconde avant de refaire la fonction: de plus lambda fais que la fct ne s'eexecute pas immediatement, et d'attendre jusqu'a ce que la condition soit satisfaite
        animation(0) # on fait demarer lanimation le zero cest le debut soit le count 0
class Sounds():
    def __init__(self,file):
        self.file = self.checkFile(file)
        self.sfx = pg.mixer.Sound(self.file)
        self.running = False

    def checkFile(self,file): #avant meme de commencer on check si l'image n'a pas de probleme
            try:
                pg.mixer.Sound(file)
            except Exception as e:
                print(e)
                return None
            return file
    def getSfx(self):
         return self.sfx
    def play(self):
        self.getSfx().play()
        self.running = True
    def playForever(self):
        self.getSfx().play(loops=-1)
        self.running = True
    def stop(self):
        self.getSfx().stop()
        self.running = False
    def getStatus(self):
        return self.running
        
       
         
    # to play insert getsfx.play()      
class Music():
    def __init__(self,file):
        self.checkFile(file)
        self.running = False
   
    def checkFile(self,file): #avant meme de commencer on check si l'image n'a pas de probleme
        try:
            pg.mixer.music.load(file)
        except Exception as e:
            print(e)
            return None
        return pg.mixer.music.load(file)
    def play(self):
        pg.mixer.music.play()
        self.running = True
    def playForever(self):
        pg.mixer.music.play(loops=-1)
        self.running = True
    def stop(self):
        pg.mixer.music.stop()
        self.running = False
    def getStatus(self):
        return self.running
           
          
             
def randomAdvertisement(app):
    if hasattr(app,'payment') and app.payment:
             return 
    if hasattr(app,'user') and app.user.getUserLevel() >= 1:
                 if hasattr(app,'activeAds'):
                      while app.activeAds:
                           temp = app.activeAds.pop()
                           if hasattr(temp,'sound') and temp.sound is not None:
                                temp.sound.stop()
                           if hasattr (temp,'popUp') and temp is not None and temp.popUp.winfo_exists():
                                temp.popUp.destroy() # it removes the ad from the list and this u remove it individualy
                 return 
    if hasattr(app,'payingState') and app.payingState:
         app.after(5000, lambda:randomAdvertisement(app))
         return 
         
    data1 = DataAds("ads/dataAds(Sheet1)-3.csv")
    ad = AdsPermanent(app,data1,random.randint(200,400),random.randint(200,500),False,0)

    if not hasattr(app, 'activeAds'): # or else it will get swept up
         app.activeAds = []# hasattr check if an object has an attribute or not,  so i gave the app a new attribute, of a list and im gonna store in the list the object ads.
    app.activeAds.append(ad) # winfo_exists tells us if the window is active or not
    app.activeAds = [adTemp for adTemp in app.activeAds if adTemp.winfo_exists()] #removes the closed ads from the list (its checking the show which returns a popUp so the window Frame of the popup)

             
    delay = random.randint(15000, 30000)
    app.after(delay, lambda:randomAdvertisement(app))

class AdsPermanent(ctk.CTkFrame): # objet ad permanent
    def __init__(self,master,dataAds,height,width,banner,order):
        super().__init__(master)
        self.master = master

        self.name = str(random.choice(dataAds.getAllNamesList()))
        if not self.name in dataAds.getAdNameListP():
             self.state= False
        else:
             self.state =True 

        if self.state == True:

            self.sound = None
            self.soundName = dataAds.getAdSpecificP(self.name)["soundName"]
            self.banner = banner
            self.order = order

            if dataAds.getAdSpecificP(self.name)["sound"]:
                self.sound = Sounds(f"{self.soundName}")   

            self.skippable = dataAds.getAdSpecificP(self.name)["skip"]
            self.height = height
            self.width = width
            self.x = 0
            self.y = 0
            self.dataAds = dataAds
            self.imageFile = dataAds.getAdSpecificP(self.name)["image"] #image link

            if self.dataAds.getAdSpecificP(self.name)["Gif"] == False:
                self.image = ImageConfig(self.imageFile, self.imageFile,self.width,self.height)       
                self.img_label = None

            if self.banner == False:
                self.x = random.randint(0,800) # check what it is exactly
                self.y = random.randint(0,400)
                self.popUp = self.createPopUp()
                self.show()
            else:
                self.popUp = self.createBanner()
        else:
             self.popUp = self.createGraph()

        
        
        #implement the window and the image/gif preferable add a if gif option true or false
        '''
        if skippable then add an exit if not make it so the user has to wait at least 30 seconds before they can get rid of it
        '''
    def createGraph(self):
            popUp = None
            self.master.update_idletasks() # assures that the ad1 behaves like the others because it creates the window too fast. so like this is like telling the program to take a breather before doing things
            popUp = ctk.CTkToplevel(self.master, fg_color= "white")
            popUp.transient(self.master)
                       
            popUp.geometry(f"300x300+100+50") # check if the order is correct
            popUp.resizable(False,False)
            popUp.overrideredirect(True) # removes the small bar in the top
            popUp.update_idletasks() # so that it doesnt show up empty (without the image)
                        
          #creation des graphiques
            fig = plt.figure(figsize=(3.0,3.0), facecolor="#8adccd")
         
            # graphique 1 - déchets
            ax2 = plt.subplot(111)
            ax2.set_facecolor("#9fb498")
            ax2.pie([3,17,40,20,10,6,4], labels=["agriculture", "autres","emballages","construction","automobile","éléctricité / électroniques","ménages, loisirs et sports"],colors=["#ffb37c","#ffe77c","#e5ff7c","#7cffbb","#7cb5ff","#c07cff","#ff7cde"] ,autopct="%1.0f%%", startangle=90,textprops={'fontsize':3.5})
            ax2.set_title("Déchets plastique et polution marine",fontsize=5)
         
            plt.tight_layout()
         
            canvas = FigureCanvasTkAgg(fig, master=popUp)
            canvas.draw()
            canvas.get_tk_widget().pack(expand=True, fill="both", padx=10, pady=10)
            
            exitButton = ctk.CTkButton(popUp, text= "Quitter", command= lambda: popUp.destroy(), fg_color= "red")
            exitButton.place(x=10 ,y= 10)
            return popUp
         
    def createPopUp(self):
        popUp = None
        popUp = ctk.CTkToplevel(self.master, fg_color= "white")
        popUp.transient(self.master) # prevent the popup from going behind the screen, so it kind of like it ties it to the main screen
               
        popUp.geometry(f"{self.width}x{self.height}+{self.x}+{self.y}") # check if the order is correct
        if self.dataAds.getAdSpecificP(self.name)["Gif"] == False:
            self.img_label = ctk.CTkLabel(popUp, text = '', image = self.image.getImage())         
            self.img_label.place(x = 0, y = 0)
        else:
            self.gifImg = GifImage(popUp, self.imageFile,0,0,self.width,self.height,95)
                
        popUp.resizable(False,False)
        
        if self.skippable:
            #dont forget to add the picture
            if self.sound != None:
                self.sound.playForever() # check this again
                popUp.overrideredirect(True)
                def checkButton():
                    popUp.destroy()
                    self.sound.stop()
                exitButton = ctk.CTkButton(popUp, text= "Quitter", command= lambda: checkButton(), fg_color= "red")
                exitButton.place(x=10 ,y= 10)
            else:
                popUp.overrideredirect(True)
                exitButton = ctk.CTkButton(popUp, text= "Quitter", command= lambda: popUp.destroy(), fg_color= "red")
                exitButton.place(x=10 ,y= 10)
        else:
            popUp.overrideredirect(True) # removes the small bar in the top
            self.timer = Timer(popUp,10)
            self.timer.updateTimerWithPrintAds()
            if self.sound != None:
                self.sound.playForever()
            
            def checkButton():
                popUp.destroy()
                if  self.sound != None:
                    self.sound.stop()
            
            def unlockExit():
                exitButton = ctk.CTkButton(popUp, text= "Quitter", command= lambda: checkButton(), fg_color= "red")
                exitButton.place(x=10 ,y= 10)
                
            
            popUp.after((self.timer.getSeconds() * 1000) + 2 , lambda: unlockExit())
            
           
        return popUp
    def createBanner(self):
        popUp = None
        self.master.update_idletasks() # assures that the ad1 behaves like the others because it creates the window too fast. so like this is like telling the program to take a breather before doing things
        popUp = ctk.CTkToplevel(self.master, fg_color= "white")
        popUp.transient(self.master)

        
        if self.order == 1 : # ad number one will be at the bottom
            self.x = self.master.winfo_x() + 10
            self.y = self.master.winfo_y() + 70
            self.width = 100
            self.height = 400
        elif self.order == 2:
            self.x = self.master.winfo_x() + 890 
            self.y = self.master.winfo_y() + 70
            self.width = 100
            self.height = 400
        elif self.order == 3:
            self.x = self.master.winfo_x() + 250
            self.y = self.master.winfo_y() + 510
            self.width = 500
            self.height = 50
        elif self.order == 4:
            self.x = self.master.winfo_x() + 485 # le winfo gets the exact coordinated of the window in real time
            self.y = self.master.winfo_y() - 15
            self.width = 300
            self.height = 20
        elif self.order == 5:
            self.x = 0
            self.y = 0
            self.width = 1000
            self.height = 800
        else:
            print("order doesn't exist")

        popUp.geometry(f"{self.width}x{self.height}+{self.x}+{self.y}") # check if the order is correct
        if self.dataAds.getAdSpecificP(self.name)["Gif"] == False:
            self.img_label = ctk.CTkLabel(popUp, text = '', image = self.image.getImage(), width= self.width, height= self.height)         
            self.img_label.place(x = 0, y = 0)
        else:
            self.gifImg = GifImage(popUp, self.imageFile,0,0,self.width,self.height,70)
                        
        popUp.resizable(False,False)
        popUp.overrideredirect(True) # removes the small bar in the top
        popUp.update_idletasks() # so that it doesnt show up empty (without the image)
        return popUp
               
    def show(self):
        return self.popUp
    def deleteBanner(self):
        self.popUp.update_idletasks() # removes the spike, smoother transition
        self.popUp.destroy()

   
             
        
class Card():
    def __init__(self,id,name,family,number,expiration,postal):
        self.id = id
        self.name = name
        self.family = family
        self.number = number
        self.expiration = expiration
        self.postal = postal
        self.valid = False

    def setId(self, id):
        self.id = id
    def setName(self, name):
        self.name = name
    def setFamily(self, family):
        self.family = family
    def setNumber(self, number):
        self.number = number
    def setExpiration(self, expiration):
        self.expiration = expiration
    def setPostal(self, postal):
        self.postal = postal
    def setValid(self, valid):
        self.valid = valid
    #getters
    def getId(self):
        return self.id
    def getName(self):
            return self.name
    def getFamily(self):
            return self.family
    def getNumber(self):
            return self.number
    def getExpiration(self):
            return self.expiration
    def getPostal(self):
            return self.postal
    def getValidity(self):
         return self.valid
    
    def checkValidity(self, card):
        if card.getId() == self.getId() and card.getNumber() == self.getNumber() and card.getExpiration() == self.getExpiration() and card.getPostal() == self.getPostal():
            self.setValid(True)
            
        return




    
def eventWindowManager(event,ads,state):
    if state:
        for i in ads:
            if isinstance(i, AdsPermanent):
                i.show().withdraw()
            if not isinstance(i, AdsPermanent):
                            i.withdraw()
    if state == False:
        for i in ads:
            if isinstance(i, AdsPermanent):
                i.show().deiconify()
                i.show().lift()
            else:
                 i.deiconify()
                 i.lift()
def checkAdRemoval(app,level,payment):

    if (level >= 1) or (payment == True ): # change this
        return
    else:
        app.after(10000, lambda:randomAdvertisement(app))  
         
 
        

#app = ctk.CTk()
pg.mixer.init()
#app.geometry("800x400")
#data1 = DataAds("ads/dataV2.csv")
#music = Music("sfx/background.wav")
#music.play()
#img1 = ImageConfig("assets/mainMenu.jpeg","assets/mainMenu.jpeg",800,400)
#my_label = ctk.CTkLabel(app, text="", image=img1.getImage())
#my_label.pack(pady=10)
#fishimg = GifImage(app,"assets/ocean.gif",150, 25, 100, 25, 50) # to fix the sizing
#ad = AdsPermanent(app,data1,random.randint(100,400),random.randint(50,200),False,0)
#ad2 = AdsPermanent(app,data1,100,100,True,1)
#app.after(10, randomAdvertisement) 
#clickBtnSfx = Sounds("sfx/button.wav")
#clickBtnSfx.play()

#app.mainloop()
  

#soundtest = Sounds("sfx/tester3.wav")
#soundtest = pg.mixer.Sound("sfx/tester3.wav")
#soundtest.play()

#data1 = DataAds("ads/dataAds(Sheet1).csv") #jsp honestly
#print(data1.getFishEncyclopedia())

#le lien du fichier ne fonctionne pas correctement, faut voir cest quoi le probleme avec le fichier
#wshhh
