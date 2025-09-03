from telescrape import mainscraper
import tkinter.font as tkFont
import asyncio
import customtkinter
import getpass
import threading
import time as time_module
import json
import os
from entryapi import entryapi
from datetime import datetime, timedelta, time
import re
import webbrowser
import subprocess

##################################################



##################################################
tugas = []                                       #
data = []                                        #
n = 0                                            #
scrape_button = None                             #
waktu = datetime.now()                           #
##################################################


##################################################
usersystem = getpass.getuser()
flag = "white"
textflag = "black"
app = customtkinter.CTk()
app.configure(fg_color=f"{flag}")        
app.geometry("1080x600")
app.columnconfigure(0, minsize=200)
app.columnconfigure(1, minsize=400)
app.columnconfigure(2, minsize=400)
app.rowconfigure((0, 1, 2), weight=1)
app.resizable(False, False)
app.title("airdroplister")
####################################################################################################


def background_loop():
    while True:
        scrapingtele()   # panggil scraping sekali
        time.sleep(3600)
        

def update_gui_from_thread(): teks.configure(text=time_module.strftime("%H:%M", time_module.gmtime())) 
threading.Thread(target=lambda: app.after(0, update_gui_from_thread)).start()

def kirim_notifikasi(judul, pesan, gambar_path="/home/niky/code/project/airdroplister/alya.jpg"):
    if gambar_path:
        subprocess.run(['notify-send', '-i', gambar_path, judul, pesan])
    else:
        subprocess.run(['notify-send', judul, pesan])

def cek_tugas_dan_notif():
    if not os.path.exists("airdroptask.json"):
        return

    try:
        with open("airdroptask.json", "r") as file:
            content = json.load(file)
            tasks = content.get("airdroptask", [])

            for task in tasks:
                waktu_tugas = datetime.fromisoformat(task["time"])
                sekarang = datetime.now()

                # untuk ngecek waktu
                if waktu_tugas <= sekarang:
                    # Check morning notification (sekitar pukul 9 pagi)
                    if not task.get("notified_morning", False) and sekarang.time() >= time(9, 0, 0):
                        kirim_notifikasi("Reminder Airdrop Pagi", f"{task['task']} - {task['status']}")
                        task["notified_morning"] = True

                    # Check evening notification (sekitar jam 5 sore)
                    if not task.get("notified_evening", False) and sekarang.time() >= time(17, 0, 0):
                        kirim_notifikasi("Reminder Airdrop Sore", f"{task['task']} - {task['status']}")
                        task["notified_evening"] = True

        # Save back the updated task list with notifications sent
        with open("airdroptask.json", "w") as file:
            json.dump(content, file, indent=2)

    except Exception as e:
        print("Error saat cek tugas:", e)

def start_notif_checker():
    def background_task():
        while True:
            cek_tugas_dan_notif()  
            app.after(0, update_gui_from_thread) 
            time_module.sleep(30)
    

    threading.Thread(target=background_task, daemon=True).start()



####################################################################################################



my_font = customtkinter.CTkFont(family="Arial", size=55, slant='italic')
teks = customtkinter.CTkLabel(
    app,
    text=time_module.strftime("%H:%M", time_module.gmtime()),
    font=my_font,
    bg_color=f"{flag}",
    text_color=f"{textflag}"
)
teks.grid(column=0, row=0, pady=20, padx=10, sticky="nw")

# frame1
frame1 = customtkinter.CTkScrollableFrame(app, width=400, corner_radius=15)
frame1.grid(column=1, row=0, pady=10, padx=10, sticky="nswe", rowspan=2)
frame1.columnconfigure((0, 1, 2), weight=1)
frame1.rowconfigure((0, 1, 2), weight=1)

# frame2
frame2 = customtkinter.CTkScrollableFrame(app, corner_radius=15, height=480)
frame2.grid(column=2, row=0, pady=(10, 0), padx=10, sticky="nswe")
frame2.rowconfigure((0, 1, 2), weight=1)
frame2.columnconfigure((0, 1, 2), weight=1)

def masukantugas():
    global tugas
    waktu = datetime.now()
    ##############################
    def submit():
        task = {
            "time": waktu.isoformat(),
            "task": api.get("0.0", "end-1c"),
            "link": hashapi.get("0.0", "end-1c"),
            "status": "ongoing" if checkbox_1.get() else "waitlist" if checkbox_2.get() else "none"
        }
        tugas.append(task)
        save_task(task)
        tugaslist()
        formtugas.destroy()

    ##############################
    formtugas = customtkinter.CTk()
    formtugas.geometry("350x350")
    formtugas.title("insert new task")
    formtugas.columnconfigure((0,1,2), weight=1)
    formtugas.rowconfigure((0,1,2), weight=1)
    formtugas.resizable(False, False)
    formtugas._set_appearance_mode("dark")

    frame = customtkinter.CTkFrame(formtugas)
    frame.grid(column=1, row=0, pady=20, padx=20, sticky="nswe", rowspan=3)
    frame.rowconfigure((0,1,2), weight=1)
    frame.columnconfigure((0,1,2), weight=1)

    framepembungkus = customtkinter.CTkFrame(frame)
    framepembungkus.grid(column=1, row=1, pady=10, padx=10)
    framepembungkus.rowconfigure((0,1,2,3,4), weight=1)
    framepembungkus.columnconfigure((0,1,2), weight=1)

    #insert task and value
    labelapi = customtkinter.CTkLabel(framepembungkus, text="insert task")
    labelapi.grid(column=1, row=0, padx=18, pady=0, sticky="ws")
    api = customtkinter.CTkTextbox(framepembungkus, height=25)
    api.insert("0.0", "")
    api.grid(column=0, row=1, padx=10, pady=2, columnspan=3)

    labelhashapi = customtkinter.CTkLabel(framepembungkus, text="insert link")
    labelhashapi.grid(column=1, row=2, padx=15, pady=0, sticky="ws")
    hashapi = customtkinter.CTkTextbox(framepembungkus, height=25)
    hashapi.insert("0.0", "")
    hashapi.grid(column=0, row=3, padx=10, pady=2, columnspan=3)

    #status
    framecheckbox = customtkinter.CTkFrame(framepembungkus, height=50)
    framecheckbox.grid(column=1, row=4, padx=10, pady=10)
    framecheckbox.columnconfigure((0,1,2), weight=1)

    checkbox_1 = customtkinter.CTkCheckBox(framecheckbox, text="ongoing")
    checkbox_1.grid(column=0, row=0, padx=10, pady=10)

    checkbox_2 = customtkinter.CTkCheckBox(framecheckbox, text="waitlist")
    checkbox_2.grid(column=2, row=0, padx=10, pady=10)

    tombolsubmit = customtkinter.CTkButton(framepembungkus, text="tambah", command=submit)
    tombolsubmit.grid(column=1, padx=10, pady=10)


    formtugas.mainloop()

def save_task(task):
    try:
        if os.path.exists("airdroptask.json"):
            with open('airdroptask.json', 'r') as file:
                content = json.load(file)
        else:
            content = {"airdroptask": []}
    except json.JSONDecodeError:
        content = {"airdroptask": []}

    content["airdroptask"].append(task)

    with open("airdroptask.json", "w") as file:
        json.dump(content, file, indent=2)


def tugaslist():
    my_font = customtkinter.CTkFont(family="Arial", size=20, weight="bold", slant='italic')
    global n
    n = 0
    daftar = []

    if not os.path.exists("airdroptask.json"):
        return
    
    try:
        with open('airdroptask.json', 'r') as file:
            content = json.load(file)
            daftar = content.get("airdroptask", [])
    except json.JSONDecodeError:
        return 
    
    for widget in frame2.winfo_children():
        widget.destroy()
    
    n = 0

    if len(daftar) != 0:
        for item in daftar:
            tugasframe = customtkinter.CTkFrame(frame2, corner_radius=10, fg_color="#d200fc")
            tugasframe.grid(column=0, row=n, padx=10, pady=10, sticky="we", columnspan=3)
            tugasframe.columnconfigure((0,1,2), weight=1)
            tugasframe.rowconfigure((0,1,2), weight=1)

            pembungkustask = customtkinter.CTkFrame(tugasframe, fg_color="transparent")
            pembungkustask.grid(column=0, row=0, padx=10, pady=10, columnspan=3, sticky='we')

            labeltask = customtkinter.CTkLabel(pembungkustask, text=f"{item["task"].upper()}  / {item["status"].upper()}", font=my_font, text_color="white")
            labeltask.grid(column=0, row=0, padx=10, pady=5, sticky="w")

            labeltime = customtkinter.CTkFrame(tugasframe, height=50, corner_radius=20, fg_color="#4a4a4a")
            labeltime.grid(column=0, row=1, padx=10, pady=5, columnspan=3, sticky="we")

            timec = customtkinter.CTkLabel(labeltime, text=f"{item['time']}", text_color="white")
            timec.grid(column=0, row=0, padx=10, pady=10)

            tombolstatuschange = customtkinter.CTkButton(tugasframe, text="ubah", command=lambda nomor=n: changestatus(nomor))
            tombolstatuschange.grid(column=0, row=2, padx=10, pady=10, sticky="w")

            tombolhapustask = customtkinter.CTkButton(tugasframe, text="hapus", command=lambda nomor=n: deletetask(nomor))
            tombolhapustask.grid(column=1, row=2, padx=10, pady=10, sticky="w")

            n += 1

    
def update_result_text():
    global nomordata
    my_font = customtkinter.CTkFont(family="Arial", size=20, weight="bold", slant='italic')
    global n
    n = 0
    # Hapus semua widget (frame) sebelumnya
    for widget in frame1.winfo_children():
        widget.destroy()


    # Menambahkan frame untuk setiap item di data
    for item in data:
            resultframe = customtkinter.CTkFrame(frame1, corner_radius=10, fg_color='violet')
            resultframe.grid(column=0, row=n, padx=20, pady=10, sticky="we", columnspan=3)
            resultframe.columnconfigure((0,1,2), weight=1)
            resultframe.rowconfigure((0,1,2), weight=1)

            teks = customtkinter.CTkLabel(resultframe, text="NEW AIRDROP", font=my_font, text_color="white")
            teks.grid(column=0, row=0, padx=5, pady=5, sticky="w")

            framedrop = customtkinter.CTkFrame(resultframe)
            framedrop.grid(column=0, row=1, padx=10, pady=10, columnspan=3)

            resultlabel = customtkinter.CTkLabel(framedrop, text=item, font=("Helvetica", 12))
            resultlabel.grid(column=0, row=1, padx=10, pady=10, sticky="w", columnspan=3)

            tomboltambahtugas = customtkinter.CTkButton(resultframe, text="TAMBAH", command=lambda item=item: addtaskfromscrape(item))
            tomboltambahtugas.grid(column=0, row=n+2, padx=20, pady=10)

            tombolkelink = customtkinter.CTkButton(resultframe, text="LINK", command=lambda item=item: openlink(item))
            tombolkelink.grid(column=2, row=n+2, padx=20, pady=10)
            
            n += 1

def main():
    #main program
        global n, flag, scrape_button, data

        start_notif_checker()
        tugaslist()
        k = n 
        
        tombolmode = customtkinter.CTkButton(app, text="MODE", command=modeapperance)
        tombolmode.grid(column=0, row=2, pady=10, padx=10, sticky="sew")

        #frame 1        
        if can_scrape_now():
            scrape_button = customtkinter.CTkButton(app, text="scrape", command=scrapingtele, width=100)
            scrape_button.grid(column=1, row=2, padx=10, pady=10, sticky="we")
        else:
            data = load_scraped_data_if_valid()
            update_result_text()

            label = customtkinter.CTkLabel(app, text="Scrape tersedia setelah 24 jam", text_color="lightgreen")
            label.grid(column=1, row=2, padx=10, pady=10, sticky="we")
    
        tempattombol = customtkinter.CTkFrame(app, height=300)
        tempattombol.grid(column=2, row=2, pady=(0, 10), padx=20, sticky="swe", columnspan=3)
        tempattombol.columnconfigure((0, 1, 2), weight=1)

        tomboltambahtugas = customtkinter.CTkButton(tempattombol, text="tambah", command=masukantugas)
        tomboltambahtugas.grid(column=1, row=0, padx=10, pady=10, sticky="we")


    ###########################################################################################
        k += 1

        threading.Thread(target=background_loop, daemon=True).start()
        app.mainloop()

#########################################################################################

#def deletetask
def deletetask(n):
    with open("airdroptask.json", "r") as file:
        content = json.load(file)

    if "airdroptask" in content and 0 <= n < len(content["airdroptask"]):
        del content["airdroptask"][n]

    with open("airdroptask.json", 'w') as f:
        json.dump(content, f, indent=2)
    
    tugaslist()


#change status
def changestatus(n):

    def submit():

        with open("airdroptask.json", "r") as file:
            read = json.load(file)

        newstatus = "ongoing" if checkbox_1.get() else "waitlist" if checkbox_2.get() else "none"
        read["airdroptask"][n]["status"] = newstatus

        with open("airdroptask.json", "w") as file:
            input = json.dump(read, file, indent=2)

        tugaslist()
        
    #window
    window = customtkinter.CTk()
    window.geometry("250x150")
    window.resizable(False, False)
    window.columnconfigure((0,1,2), weight=1)
    window.rowconfigure((0,1,2), weight=1)

    framecheckbox = customtkinter.CTkFrame(window, height=50)
    framecheckbox.grid(column=1, row=0, padx=10, pady=10)
    framecheckbox.columnconfigure((0,1,2), weight=1)

    checkbox_1 = customtkinter.CTkCheckBox(framecheckbox, text="ongoing")
    checkbox_1.grid(column=0, row=0, padx=10, pady=10)

    checkbox_2 = customtkinter.CTkCheckBox(framecheckbox, text="waitlist")
    checkbox_2.grid(column=2, row=0, padx=10, pady=10)

    tombolsubmit = customtkinter.CTkButton(window, text="ganti status", command=submit)
    tombolsubmit.grid(column=1, row=1, padx=10, pady=10)


    window.mainloop()

#direct to link
def openlink(link):
    linkpattern = r"https://[^\s]+"
    match = re.findall(linkpattern, link)
    link = "".join(match)
    print(link)
    webbrowser.open(link)

#from telegram data insert to taskmanager
def addtaskfromscrape(rawdata):
    global waktu
    pattern = r"New (Airdrops|Waitlist)\s*:\s*([^\n\r]+)"
    linkpattern = r"https://[^\s]+"
    match = re.search(pattern, rawdata)
    linkpattern = re.findall(linkpattern, rawdata)
    link = "".join(linkpattern)
    name = None

    if match:
        airdrop_name = match.group(2).strip()
        name = f"{airdrop_name}"

    task = {
            "time": waktu.isoformat(),
            "task": f"{name}",
            "link": f"{link}",
            "status": "ongoing"
        }
    
    save_task(task)
    tugaslist()

    
# Ubah mode tampilan layar app
def modeapperance():
    global flag
    global textflag
    if flag == "black":
        flag = "white"
        app.configure(fg_color=f"{flag}")
        teks.configure(text_color="black")
    elif flag == "white":
        flag = "black"
        app.configure(fg_color=f"{flag}")
        teks.configure(text_color="white")
        
        
# Fungsi untuk mengambil data dan menampilkan di GUI
def scrapingtele():
    global data, scrape_button 

    if scrape_button:
        scrape_button.destroy()
        scrape_button = None 
    
    save_scrape_time()

    # cek file user.json
    if not os.path.exists("user.json"):
        print("File 'user.json' tidak ditemukan.")
        return  
    
    try:
        with open("user.json", "r") as file:
            read = json.load(file)
        
        if read.get("api") == "" or read.get("hashapi") == "":
            masukindata = entryapi()
            masukindata.main()
            return

        sc = mainscraper(read["api"], read["hashapi"])

        def runscrape():
            # bikin event loop baru biar gak bentrok sama loop tkinter
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            result = loop.run_until_complete(sc.scrapingdata())
            loop.close()

            data.extend(result)

            with open("tempfile.json", "w") as f:
                json.dump({
                    "timestamp": datetime.now().isoformat(),
                    "data": result
                }, f, indent=2)

            # update GUI di main thread
            app.after(100, update_result_text)

        threading.Thread(target=runscrape, daemon=True).start()
    
    except json.JSONDecodeError:
        print("maaf terjadi kesalahan")


####################scraping purpose only##############################

def save_scrape_time():
    with open("last_scrape.json", "w") as file:
        json.dump({"last_scrape": datetime.now().isoformat()}, file)

def get_last_scrape_time():
    if not os.path.exists("last_scrape.json"):
        return None
    try:
        with open("last_scrape.json", "r") as file:
            data = json.load(file)
            return datetime.fromisoformat(data.get("last_scrape"))
    except (json.JSONDecodeError, KeyError, ValueError):
        return None

def can_scrape_now():
    last_time = get_last_scrape_time()
    if not last_time:
        return True
    return datetime.now() - last_time >= timedelta(hours=24)

def load_scraped_data_if_valid():
    if not os.path.exists("tempfile.json"):
        return []

    try:
        with open("tempfile.json", "r") as f:
            content = json.load(f)
            timestamp = datetime.fromisoformat(content.get("timestamp"))
            if datetime.now() - timestamp < timedelta(hours=24):
                return content.get("data", [])
    except (json.JSONDecodeError, KeyError, ValueError):
        pass

    return []

#########################################################################################

if __name__ == "__main__":
    main()

