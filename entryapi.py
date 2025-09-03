import customtkinter
from tkinter import messagebox
import json

class entryapi:
    def __init__(self):
        self.app = customtkinter.CTk()
    
    def insert(self, api, hashapi):
        self.api = api
        self.hashapi = hashapi

        try:
            with open("user.json", "r") as file:
                content = file.read().strip()
                if content:
                    read = json.loads(content)
                else:
                    read = {}
        except FileNotFoundError:
            read = {}
        
        read["api"] = self.api
        read["hashapi"] = self.hashapi
        
        with open("user.json", "w") as file:            
            data = json.dump(read,file, indent=2)
        
        messagebox.showinfo("Success", "API & HashAPI berhasil disimpan!")
        

    def main(self):
        app = self.app
        #setting
        app.geometry("500x500")
        app.columnconfigure((0,1,2), weight=1)
        app.rowconfigure((0,1,2), weight=1)
        app.resizable(False, False)
        
        frame = customtkinter.CTkFrame(app)
        frame.grid(column=1, row=0, pady=10, padx=10, sticky="nswe", rowspan=3)
        frame.rowconfigure((0,1,2), weight=1)
        frame.columnconfigure((0,1,2), weight=1)

        framepembungkus = customtkinter.CTkFrame(frame)
        framepembungkus.grid(column=1, row=1, pady=10, padx=10)
        framepembungkus.rowconfigure((0,1,2,3,4), weight=1)
        framepembungkus.columnconfigure((0,1,2), weight=1)

        #to get api
        labelapi = customtkinter.CTkLabel(framepembungkus, text="api")
        labelapi.grid(column=1, row=0, padx=18, pady=0, sticky="ws")
        api = customtkinter.CTkTextbox(framepembungkus, height=50)
        api.insert("0.0", "insert your api here")
        api.grid(column=1, row=1, padx=2, pady=2, columnspan=3)

        labelhashapi = customtkinter.CTkLabel(framepembungkus, text="hashapi")
        labelhashapi.grid(column=1, row=2, padx=15, pady=0, sticky="ws")
        hashapi = customtkinter.CTkTextbox(framepembungkus, height=50)
        hashapi.insert("0.0", "insert your hashapi here")
        hashapi.grid(column=1, row=3, padx=10, pady=2, columnspan=3)

        tombolsubmit = customtkinter.CTkButton(framepembungkus, text="submit", command=lambda: self.insert(api.get("0.0", "end-1c"), hashapi.get("0.0", "end-1c")))
        tombolsubmit.grid(column=0, row=4, padx=10, pady=10, sticky="we", columnspan=3)

        app.mainloop()



