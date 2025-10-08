import os
class utilities:
    def install_modules(modules):
        import subprocess
        i = 0
        while i < len(modules):
            try:
                imported_module = __import__(modules[i])
                globals()[modules[i]] = imported_module
                print(f"Successfully imported {modules[i]}")
            except ImportError:
                try:
                    subprocess.run(["pip","install", modules[i]], check=True)
                    print("Module installation successful!" + " ---> " + modules[i])
                    try:
                        imported_module = __import__(modules[i])
                        globals()[modules[i]] = imported_module
                    except ImportError:
                        print("Error importing module --->" + modules[i])
                    continue
                except subprocess.CalledProcessError:
                    print("Error fetching module --->" + modules[i])
            i = i + 1
    def find_files(folder,accepted_types):
        """Finds all files within a folder, takes path to folder and returns a list of files"""
        all_files = []
        i = 0
        while i < len(os.listdir(folder)):
            file_path = os.path.join(folder, os.listdir(folder)[i])
            if (os.path.isfile(file_path)):
                for file_ending in accepted_types:
                    if file_path.endswith(file_ending):
                        all_files.append(file_path)
                        break
            i = i + 1
        print(f"Files found:")
        for file in all_files:
            print(os.path.basename(file))
        return all_files
    def store(input_list,partition,file):
     """Write a list to file at a certain partition.
     ---INPUT---
     ---PARTITION---
     ---FILE TO WRITE TO---
     """
     file = open(file,'r+')
     filelist = (str(file.read()).split('\n'))
     filelist.insert(0,'')
     if filelist.__contains__(str('____'+str(partition)+'____')) == 1:
          partition_index = filelist.index(str('____'+str(partition)+'____'))
          while (not(filelist[partition_index+1].endswith('____'))):
               filelist.pop(partition_index+1)
               if partition_index+1 >= len(filelist):
                    break
          i = 0
          while i < len(input_list):   
            filelist.insert(partition_index+1+i,input_list[i])
            i = i + 1
          filelist.pop(0)
          file.truncate(0)
          file.seek(0)
          i = 0
          filelist[0] = filelist[0].lstrip()
          while True:
            if i < len(filelist)-1:
              file.writelines(str(filelist[i]+'\n'))
            else:
              file.writelines(filelist[i])
              break
            i = i + 1
     else:
          if filelist[len(filelist)-1] != '':
            file.writelines('\n')
          file.writelines(str('____'+str(partition)+'____\n'))
          for string in input_list:
            string = str(string)
            file.writelines(string+'\n')
     file.close()
    def read(partition,file):
        """Read a list of a partition from a text file
        ---PARTITION---
        ---FILE---
        """
        file = open(file,'r+')
        filelist = (str(file.read()).split('\n'))
        output_list = []
        if filelist.__contains__(str('____'+str(partition)+'____')):
            partition_index = filelist.index(str('____'+str(partition)+'____'))
            i = partition_index + 1
            while (not(filelist[i].endswith('____'))):
                output_list.append(filelist[i])
                if i+1 >= len(filelist):
                    break
                i = i + 1
            file.close()
            return(output_list)
        else:
            file.close()
            return('LIST DOES NOT EXIST')

import tkinter
from tkinter import filedialog
from tkinter import ttk
import threading
utilities.install_modules(['os','subprocess','wikipedia','tkinter'])



def update(button=''):
    #print('update')
    #if button != '': root.after_cancel(update)
    match button:
        case '':
            pass
        case 'Quit':
            root.quit()
            return
        case 'current_server':
            current_server.set(os.path.basename(filedialog.askdirectory()).title())
        case 'update_server':
            update_server.set(os.path.basename(filedialog.askdirectory()).title())
    #root.after(100, update)

root = tkinter.Tk(className="Sample GUI")

current_server = tkinter.StringVar()
update_server = tkinter.StringVar()
current_server.set("Select Current Server")
update_server.set("Select Update Server")

root.geometry('700x500')
content = ttk.Frame(root, padding=(12,12,12,12))
content.grid(column=0, row=0)
frame = ttk.Frame(content, borderwidth=20, relief="ridge", width=700, height=500)
frame.grid(column=0, row=0, columnspan=2, rowspan=2, sticky=(tkinter.N, tkinter.S, tkinter.E, tkinter.W))
image = tkinter.PhotoImage(file='minecraft_icon.png')
label = ttk.Label(frame, image=image).grid(column=0, row=0)
title = (ttk.Label(content, text="Minecraft Server Updating Utility").grid(column=0, row=0, columnspan=2))
button = (ttk.Button(content, textvariable=current_server, command=lambda: update('current_server')).grid(column=0, row=1))
button = (ttk.Button(content, textvariable=update_server, command=lambda: update('update_server')).grid(column=1, row=1,))
root.resizable(True, True)
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
content.columnconfigure(0, weight=1)
content.columnconfigure(1, weight=1)
content.rowconfigure(1, weight=1)

update()
root.mainloop()
print('end')