import tkinter as tk
from tkinter import *
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import random

# ran on python 3.11.3 64-bit (Microsoft Store)

#defining some variables here to make it easier to adjust settings..
moistureSpeedDecrease = 2000 #Speed at which plants moisture decreases in milliseconds
moistureAddValue = 15 #change this value to change how much moisture gets added per click
threshold = 25 # alter this value if  you want a higher or lower threshold that will alert you should the plant go below it.
background = 'light blue' #change background colour here
decreaseAmount = 1 #How much you want moisture to decrease each time.

#tkinter/matplotlib basics required to make them work
root = Tk()
root.title("Plant Water Simulation")
root.config(background= background)
fig, ax = plt.subplots()
filePath = "moistureLevels.txt" #define the filename. ensure not to double up extension (example: file.txt.txt)
#main code goes here

#Indexes, once appended to, each label and button should have a mirrored value in the index. You do not have to touch these.
#for example moistureLevels[0] would be Moisture Level for Plant 1 and plantlabels[0] would be label for Plant 1.
moistureLevels = []
plantlabels = []

#this reads file from filePath and will append each line from it into a separate value within the index.
def readFromFile(filePath):
    with open(filePath, 'r') as file:
        for i, line in enumerate(file):
            moistureLevels.append(line.strip()) 
readFromFile(filePath)

#appends the values from index into the text file, this works fine as old values are deleted.
def appendFile():
    global moistureLevels
    with open(filePath, 'a') as file:
        for i in range(10):
            file.write(str(moistureLevels[i]) + "\n")

#this deletes all values in the text file. call this function BEFORE appending the new values or you'll just delete the new values.
def ClearFile():
    with open(filePath, 'w+') as file:
        file.truncate(0)

#could not figure this part out exactly so we clear all data from the text file, then write in the new values, also as it is bound to quit button, it quits.
#does it work? Yes. Is it practical? no but refer back to the first question.
def saveFile():
    ClearFile()
    appendFile()

def quit():
    root.destroy()

#enable below print code to check if data from file was properly appended, should print even if program crashes.
#print(moistureLevels) 


#chart creation stuff; was not created by me, was too complex to figure out.
fig, ax = plt.subplots(figsize=(5, 3), tight_layout=True)
chart_canvas = FigureCanvasTkAgg(fig, master=root)  
chart_widget = chart_canvas.get_tk_widget()
chart_widget.grid(row=12, column=0, columnspan=3) 

#Create Headings to show what each column does; mostly to jsut clarify the moisture level display 
def CreateHeading():
    Label(root, text="Plant", bg=background).grid(row=0, column=0, padx=10, pady=10)
    Label(root, text="", bg=background).grid(row=0, column=1, padx=3, pady=10)
    Label(root, text="Moisture %", bg=background).grid(row=0, column=2, padx=10, pady=10)
CreateHeading()


#Create labels for each plant, need 10 so in the range use 10.
#once created labels, append each to the plantLabels index.
def CreateLabels():
    for i in range (10):
        plantlabel = Label(root, text = f"Plant {i+1}", bg = 'green', width= 20)
        plantlabel.grid(row=i+1, column=0, padx=3, pady=10)
        plantlabels.append(plantlabel)
CreateLabels()


#Create Buttons for each plant, need 10 so in the range, use 10.
def CreateButtons():
    for i in range(10):
        plantButton = Button(root, text="Water", width=20, command=lambda index=i: WaterPlant(index))
        plantButton.grid(row=i + 1, column=1, padx=3, pady=10)
CreateButtons()

#Display Moisture for each plant, need 10 so for in range, use 10.
def DisplayMoisture():
    for i in range (10):
        MoistureLabel = Label(root, textvariable = f"", bg = background) #thought could store the information here; was wrong. create empty text, config the text later.
        MoistureLabel.grid(row=i+1, column=2, padx=3, pady= 5)
DisplayMoisture()

#Function that will take the data from the index and replace the text in moisture label with that data.
#If it can't find any data in the moistureLevels index, it will just create some random data.
def addData():
    global moistureLevels
    for i in range(10):
        moisture = root.grid_slaves(row=i + 1, column=2)[0]

        
        if not moistureLevels:
            moistureLevels = [str(random.randint(1, 100)) for i in range(10)]

        moisture.config(text=moistureLevels[i])
addData() 


#Waters plants function
def WaterPlant(index):
    currentMoisture = int(root.grid_slaves(row=index + 1, column=2)[0].cget("text")) #using slaves with [0] essentially means we grab the first child (widget) in grid row index+1 and column 2.
    newMoisture = min(100, currentMoisture + moistureAddValue)
    root.grid_slaves(row=index + 1, column=2)[0].config(text=f'{newMoisture}')
    root.grid_slaves(row=index + 1, column=2)[0].config(bg=background)
    moistureLevels[index] = str(newMoisture)


#create quit button & spacer(s) because padding did not create space between widgets for some reason

spacer = Label(root , text = "")
spacer.config(bg = background)
spacer.grid(row=15)

quitButton = Button(root, text = "Quit", height = 2, width= 20, command =lambda: quit())
quitButton.grid(row=16, column=0, columnspan=3)

spacer2 = Label(root , text = "")
spacer2.config(bg = background)
spacer2.grid(row=17)

spacer3 = Label(root , text = "")
spacer3.config(bg = background)
spacer3.grid(row=11)


#creates function to decreas moisture automatically, is virtually the same as the WaterPlant function but instead removes moisture.
#runs automatically after 2000ms (2s)
def decreaseMoisture(index):
    currentMoisture = int(root.grid_slaves(row=index + 1, column=2)[0].cget("text"))
    newMoisture = max(0, currentMoisture - decreaseAmount)
    root.grid_slaves(row=index + 1, column=2)[0].config(text=f'{newMoisture}')
    root.grid_slaves(row=index + 1, column=2)[0].config(bg=background)
    root.after(moistureSpeedDecrease, decreaseMoisture, index)
    moistureLevels[index] = str(newMoisture)
    saveFile()

#calls the function per each index
for i in range(len(moistureLevels)):
    decreaseMoisture(i)

#checks moisture, if it goes below the threshold the plant label will turn red, else, it is green.
def checkMoisture(index):
    currentMoisture = int(root.grid_slaves(row=index + 1, column=2)[0].cget("text"))
    if currentMoisture < threshold:
        plantlabels[index].config(bg='red')
    else:
        plantlabels[index].config(bg='green')
    root.after(100, checkMoisture, index) #edit this line to alter how fast it checks but this should be sufficient.

# Calls the checkMoisture function per each index
for i in range(len(plantlabels)):
    checkMoisture(i)


#this function just for one, passes through the relevant information to actually create the chart.
#don't touch. seems to have breakdown when unexpectedly touched. very relatable.
#updates every 100ms (0.10s)
def updateChart(index):
    ax.clear()
    moistureLevels = [int(root.grid_slaves(row=i + 1, column=2)[0].cget("text")) for i in range(10)]
    ax.bar(range(1, 11), moistureLevels, color=['green' if level > threshold-1 else 'red' for level in moistureLevels])
    ax.set_title("Plant Moisture Level")
    ax.set_xlabel("Plant Number")
    ax.set_ylabel("Moisture Level:")
    chart_canvas.draw()
    root.after(100, updateChart, index)
updateChart(i)


#code goes before the mainloop
root.mainloop()
    
 
