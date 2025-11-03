from tkinter import *
root = Tk()
root.geometry("500x300")

def getvals():
    
    result = "Teknologi Informasi"
    resultLabel.config(text=result)
    
    print(result)

Label(root, text="Prediksi Prodi", font="ar 15 bold").grid(row=0, column=3)

nilai1 = Label(root, text="Nilai 1")
nilai2 = Label(root, text="Nilai 2")
nilai3 = Label(root, text="Nilai 3")
nilai4 = Label(root, text="Nilai 4")
nilai5 = Label(root, text="Nilai 5")
nilai6 = Label(root, text="Nilai 6")
nilai7 = Label(root, text="Nilai 7")
nilai8 = Label(root, text="Nilai 8")
nilai9 = Label(root, text="Nilai 9")
nilai10 = Label(root, text="Nilai 10")

nilai1.grid(row=1, column=2)
nilai2.grid(row=2, column=2)
nilai3.grid(row=3, column=2)
nilai4.grid(row=4, column=2)
nilai5.grid(row=5, column=2)
nilai6.grid(row=6, column=2)
nilai7.grid(row=7, column=2)
nilai8.grid(row=8, column=2)
nilai9.grid(row=9, column=2)
nilai10.grid(row=10, column=2)

nilai1value = StringVar()
nilai2value = StringVar()
nilai3value = StringVar()
nilai4value = StringVar()
nilai5value = StringVar()
nilai6value = StringVar()
nilai7value = StringVar()
nilai8value = StringVar()
nilai9value = StringVar()
nilai10value = StringVar()

# membuat bidang entry
nilai1entry = Entry(root, textvariable=nilai1value)
nilai2entry = Entry(root, textvariable=nilai2value)
nilai3entry = Entry(root, textvariable=nilai3value)
nilai4entry = Entry(root, textvariable=nilai4value)
nilai5entry = Entry(root, textvariable=nilai5value)
nilai6entry = Entry(root, textvariable=nilai6value)
nilai7entry = Entry(root, textvariable=nilai7value)
nilai8entry = Entry(root, textvariable=nilai8value)
nilai9entry = Entry(root, textvariable=nilai9value)
nilai10entry = Entry(root, textvariable=nilai10value)

nilai1entry.grid(row=1, column=3)
nilai2entry.grid(row=2, column=3)
nilai3entry.grid(row=3, column=3)
nilai4entry.grid(row=4, column=3)
nilai5entry.grid(row=5, column=3)
nilai6entry.grid(row=6, column=3)
nilai7entry.grid(row=7, column=3)
nilai8entry.grid(row=8, column=3)
nilai9entry.grid(row=9, column=3)
nilai10entry.grid(row=10, column=3)

Button(text="Cek Prediksi", command=getvals).grid(row=11, column=3)

resultLabel = Label(root, text="", font="ar 12 bold")
resultLabel.grid(row=12, column=3)

root.mainloop()

