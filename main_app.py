import customtkinter as ctk
import subprocess
import random
from googlesearch import search
import socket
import re
import firebase_admin
from firebase_admin import credentials, db, auth
import webbrowser
import threading
from tkinter import *
import tkinter as tk
import tkinter.messagebox as messagebox
from PIL import Image, ImageTk
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from tkinter import font as tkfont
import os
from tkinter import messagebox
import time
from pathlib import Path
import sys
import platform
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from pathlib import Path
import requests







sys.path.insert(0, os.path.join(os.path.dirname(__file__), "vendor"))


if getattr(sys, 'frozen', False):
    base_path = Path(sys._MEIPASS)
else:
    base_path = Path(__file__).resolve().parent

dust_folder = base_path / "dust"
sources_folder = base_path / "sources"
bundled_nmap_path = base_path / "nmap.exe"


font_path = dust_folder/"arialroundedmtbold.ttf"
pdfmetrics.registerFont(TTFont("ArialRoundedMTBold", font_path))




sss = None
def check_nmap_installed():
    """Check if Nmap is installed on the system."""
    try:
        parent_dir = os.path.abspath(os.path.join(os.getcwd(), ".."))
        
        result = subprocess.run(["nmap", "--version"], capture_output=True, text=True, check=True, cwd=parent_dir)
        
        if "Nmap version" in result.stdout:
            sss = 1
        else:
            sss = 0
    except (subprocess.CalledProcessError, FileNotFoundError):
        sss = 0 
    return sss

# Example of usage
print(check_nmap_installed())




def install_nmap():
    """Install Nmap by running the nmap.exe file in the dust folder."""
    try:
        nmap_exe_path = dust_folder / "nmap.exe"
        if nmap_exe_path.exists():
            subprocess.run([str(nmap_exe_path)], check=True)
            messagebox.showinfo("Installation", "Nmap installation completed. Please restart the application.")
            restart_app()
        else:
            messagebox.showerror("Installation Error", "nmap.exe not found in the dust folder.")
    except subprocess.CalledProcessError as e:
        messagebox.showerror("Installation Error", f"An error occurred during installation: {e}")




        
def restart_app():
    """Restart the application to recheck installation."""
    root.destroy()
    main()

def main_app_logic():
    """The main logic of the application once Nmap is confirmed installed."""
    messagebox.showinfo("Success", "Nmap is installed. Application will now run normally.")

def center_window(window, width, height):
    """Centers a Tkinter window on the screen."""
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    x = (screen_width - width) // 2
    y = (screen_height - height) // 2

    window.geometry(f"{width}x{height}+{x}+{y}")

def main():
    global root
    root = tk.Tk()

    width = 500
    height = 300
    root.geometry(f"{width}x{height}")

    center_window(root, width, height)

    root.title("Nmap Installer Check")
    
    

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("dark-blue")

    font_path = dust_folder / "arialroundedmtbold.ttf"

    font_name = "Arial Rounded MT Bold"
    if font_path.exists():
        tkfont.nametofont("TkDefaultFont").configure(family=font_name)
    else:
        print(f"Font not found at: {font_path}")

    main_frame = ctk.CTkFrame(master=root)
    main_frame.pack(pady=20, padx=20, fill="both", expand=True)

    label = ctk.CTkLabel(
        master=main_frame,
        text="Installing Requirements...",
        font=(font_name, 20, "bold")
    )
    label.pack(pady=20)

    spinner_label = ctk.CTkLabel(
        master=main_frame,
        text="",
        font=(font_name, 20, "bold")
    )
    spinner_label.pack()

    spinner_frames = ["|", "/", "-", "\\"] 

    def animate():
        for frame in spinner_frames * 10:
            spinner_label.configure(text=frame)
            root.update()
            time.sleep(0.1)

        if check_nmap_installed():

            spinner_label.destroy()
            label.destroy()

            success_label = ctk.CTkLabel(
                master=main_frame,
                text="All The Requirements Are Installed!",
                font=("Arial Rounded MT Bold", 20, "bold") 
            )
            success_label.pack(pady=20)


            check_path = sources_folder / "gg.png"
            check_image = Image.open(check_path)
            check_image = check_image.resize((30, 30)) 
            check_image = ImageTk.PhotoImage(check_image)

            continue_button = ctk.CTkButton(
                master=main_frame,
                corner_radius=12,
                fg_color="transparent",
                hover_color="#C850C0",
                border_color="#FFCC70",
                border_width=2,
                image=check_image,
                font=("Arial Rounded MT Bold", 20, "bold"),
                text=" Continue ",
                compound="right",
                command=root.destroy,
                width=300
            )
            continue_button.pack(pady=10)
        else:

            label.configure(text="Nmap is not installed.")
            spinner_label.destroy()

            install_button = ctk.CTkButton(
                master=main_frame,
                corner_radius=12,
                fg_color="transparent",
                hover_color="#C850C0",
                border_color="#FFCC70",
                font=("Arial Rounded MT Bold", 20, "bold"),  
                border_width=2,
                text="Install",
                command=install_nmap,
                width=300
            )
            install_button.pack(pady=10)


    root.after(100, animate)
    root.mainloop()

if __name__ == "__main__":
    main()







cred = credentials.Certificate(dust_folder/"scann.json")
firebase_admin.initialize_app(cred, {'databaseURL': 'https://testscan-f28dc-default-rtdb.firebaseio.com/'})

def center_window(window, width, height):
    """
    Centers the given window on the screen, accounting for window decorations.
    """
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    x = (screen_width - width) // 2
    y = (screen_height - height) // 2

    y = max(0, y - 10)  

    window.geometry(f"{width}x{height}+{x}+{y}")

app = ctk.CTk()

width = 1200
height = 660

center_window(app, width, height)

app.title("My Tester")

bg_image = Image.open(dust_folder/"background.png")
bg_image = bg_image.resize((width, height))
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = ctk.CTkLabel(app, image=bg_photo, text="")
bg_label.place(relwidth=1, relheight=1)






main_frame = ctk.CTkFrame(app, width=200, height=200) 

main_frame.grid(row=0, column=1, padx=(50, 30), pady=(30, 30), sticky="nsew")

app.grid_columnconfigure(1, weight=1)
app.grid_rowconfigure(0, weight=1)



email_icon_path =sources_folder/"person.png"
person_icon_path = sources_folder/"email.png"
lock_icon_path = sources_folder/"lock.png"

person_icon = ImageTk.PhotoImage(Image.open(person_icon_path).resize((20, 20)))
lock_icon = ImageTk.PhotoImage(Image.open(lock_icon_path).resize((20, 20)))
email_icon = ImageTk.PhotoImage(Image.open(email_icon_path).resize((20, 20)))



log_frame = ctk.CTkFrame(app, width=700, height=100)
log_frame.grid(row=1, column=1, padx=(30, 30), pady=(10, 10), sticky="nsew")

log_text = ctk.CTkTextbox(log_frame, width=600, height=80)
log_text.pack(padx=10, pady=10)

log_frame.grid_remove()

def add_log(message):
    log_text.insert("end", message + "\n")
    log_text.yview("end") 
    
    



logo_path = sources_folder/"374970.png"
logo_image = Image.open(logo_path)
logo_image = logo_image.resize((90, 90))
logo_image = ImageTk.PhotoImage(logo_image)


logo_label = ctk.CTkLabel(master=main_frame, image=logo_image, text="")
logo_label.grid(row=0, column=0, columnspan=2, padx=(100, 10), pady=(20, 10), sticky="n")
logo_label.place(x=280, y=130)

se_path = sources_folder/"se.png"
se_image = Image.open(se_path)
se_image = se_image.resize((500, 500)) 
se_image = ImageTk.PhotoImage(se_image)


se_label = ctk.CTkLabel(master=main_frame, image=se_image, text="") 
se_label.grid(row=0, column=0, columnspan=2, padx=(100, 10), pady=(20, 10), sticky="n")
se_label.place(x=560, y=90)





email_label = ctk.CTkLabel(
    master=main_frame,
    image=person_icon,
    compound="left",
    text="  Email:",
    font=("Arial Rounded MT Bold", 18, "bold")
)
email_label.grid(row=1, column=0, padx=(140, 10), pady=(10, 0), sticky="w")
email_label.place(x=150, y=250)

email_entry = ctk.CTkEntry(
    master=main_frame,
    width=350,
    font=("Arial Rounded MT Bold", 13, "bold"),
    border_color="lightblue"
)
email_entry.grid(row=2, column=0, padx=(140, 10), pady=(0, 10))
email_entry.place(x=150, y=280)

global email
email = email_entry.get()

password_label = ctk.CTkLabel(
    master=main_frame,
    image=lock_icon,
    compound="left",
    text="  Password:",
    font=("Arial Rounded MT Bold", 18, "bold")
)
password_label.grid(row=3, column=0, padx=(140, 10), pady=(10, 0), sticky="w")
password_label.place(x=150, y=330)

password_entry = ctk.CTkEntry(
    master=main_frame,
    width=350,
    show="*",
    font=("Arial Rounded MT Bold", 13, "bold"),
    border_color="lightblue"
)
password_entry.grid(row=4, column=0, padx=(140, 10), pady=(0, 10))
password_entry.place(x=150, y=360)

username_label = ctk.CTkLabel(
    master=main_frame,
    image=email_icon,
    compound="left",
    text="Username:",
    font=("Arial Rounded MT Bold", 18, "bold")
)

username_entry = ctk.CTkEntry(
    master=main_frame,
    width=350,
    font=("Arial Rounded MT Bold", 13, "bold"),
    border_color="lightblue"
)

def show_username_field():
    username_label.grid(row=5, column=0, padx=(140, 10), pady=(10, 0), sticky="w")
    username_entry.grid(row=6, column=0, padx=(140, 10), pady=(0, 10))
    username_label.place(x=150, y=410)
    username_entry.place(x=150, y=440)
    login_button.place(x=170, y=500)
    signup_button.place(x=170, y=550)

    






def signup():
    show_username_field()  
    
    def complete_signup():
        username = username_entry.get()
        email = email_entry.get()
        password = password_entry.get()
        if not email or not password or not username:
            messagebox.showerror("Signup Error", "Please fill in all fields.")
            return

        try:
            user = auth.create_user(email=email, password=password, display_name=username)
            
            db.reference("accounts").push({
                "username" : username,
                "email": email,
                "password": password
            })

            add_log(f"User created successfully: {user.uid}")
            messagebox.showinfo("Signup Successful", f"Account created for {username} ({email})")
        except Exception as e:
            add_log(f"Signup failed: {e}")
            messagebox.showerror("Signup Error", f"Error: {e}")

    signup_button.configure(text="Complete Signup", command=complete_signup)

def login():
    global email
    
    email = email_entry.get()
    password = password_entry.get()

    if not email or not password:
        messagebox.showerror("Login Error", "Please enter both email and password.")
        return

    try:
        email = auth.get_user_by_email(email)
        
        messagebox.showinfo("Welcome", f"You're logged in ^_^")
        
        bg_label.destroy()

        sidebar_frame = ctk.CTkFrame(app, width=140, corner_radius=0)
        sidebar_frame.grid(row=0, column=0, rowspan=4, sticky="nsw")

        switch_var = ctk.StringVar(value="dark")
        switch = ctk.CTkSwitch(
            master=sidebar_frame,
            text="Dark Mode",
            variable=switch_var,
            onvalue="dark",
            offvalue="light",
            font=("Arial Rounded MT Bold", 13, "bold"),
            command=lambda: ctk.set_appearance_mode(switch_var.get())
        )
        switch.grid(row=4, column=0, padx=20, pady=10)
        
        def show_log():
            log_frame.grid()
            
        

        app.after(0, show_log) 



        main_interface()
    except Exception as e:
        add_log(f"Login failed: {e}")
        messagebox.showerror("Login Error", f"Authentication failed: {e}")




google_icon = Image.open(sources_folder/"google_icon.png")
google_icon = google_icon.resize((25, 25))
google_icon = ImageTk.PhotoImage(google_icon)

signup_button = ctk.CTkButton(
    master=main_frame, 
    corner_radius=12,
    font=("Arial Rounded MT Bold", 17, "bold"),
    fg_color="transparent",
    hover_color="#C850C0",
    border_color="#FFCC70",
    border_width=2,
    text=" Sign up with ", 
    image=google_icon, 
    compound="right",
    command=signup, 
    width=300
)
signup_button.grid(row=7, column=0, columnspan=2, padx=(140, 10), pady=(5, 10), sticky="n")
signup_button.place(x=170, y=470)

login_button = ctk.CTkButton(
    master=main_frame, 
    corner_radius=12,
    fg_color="transparent",
    font=("Arial Rounded MT Bold", 17, "bold"),
    hover_color="#C850C0",
    border_color="#FFCC70",
    border_width=2,
    text="Log in", 
    command=login, 
    width=300
)
login_button.grid(row=8, column=0, columnspan=2, padx=(140, 10), pady=(5, 10), sticky="n")
login_button.place(x=170, y=415)



def main_interface():
    
    
    
    for widget in main_frame.winfo_children():
        widget.destroy()

    main_frame.grid_columnconfigure(1, weight=1)

    url_label = ctk.CTkLabel(master=main_frame, text="Enter the URL or IP:",font=("Arial Rounded MT Bold", 13, "bold"))
    url_label.grid(row=1, column=0, padx=(20, 10), pady=(10, 10), sticky="w")
    url_entry = ctk.CTkEntry(master=main_frame, width=300)
    
    url_entry.grid(row=1, column=1, padx=(10, 20), pady=(10, 10))
    
    
    messagebox.showinfo("credit", f"Sohaib Check my GitHub Repository The Link In The PDF ;)")

    scan_type_var = ctk.StringVar(value="normal")

    normal_radio = ctk.CTkRadioButton(master=main_frame, text="Normal Scan", variable=scan_type_var, value="normal",font=("Arial Rounded MT Bold", 13, "bold"))
    normal_radio.grid(row=2, column=0, padx=(20, 10), pady=(10, 10), sticky="w")
    deep_radio = ctk.CTkRadioButton(master=main_frame, text="Deep Scan", variable=scan_type_var, value="deep",font=("Arial Rounded MT Bold", 13, "bold"))
    deep_radio.grid(row=2, column=1, padx=(10, 20), pady=(10, 10), sticky="w")

    result_frame = ctk.CTkScrollableFrame(master=main_frame, width=900, height=300)
    result_frame.grid(row=4, column=0, columnspan=2, padx=(20, 20), pady=(10, 20), sticky="nsew")

    recipient_email_label = ctk.CTkLabel(
        master=main_frame,
        text="Recipient Email:",
        font=("Arial Rounded MT Bold", 13, "bold")
    )
    recipient_email_label.grid(row=5, column=0, padx=(20, 10), pady=(10, 10), sticky="w")

    recipient_email_entry = ctk.CTkEntry(
        master=main_frame,
        width=300
    )
    recipient_email_entry.grid(row=5, column=1, padx=(10, 20), pady=(10, 10))

    def process_url(input_url):
        if input_url.startswith("https://"):
            input_url = input_url[8:]
        elif input_url.startswith("http://"):
            input_url = input_url[7:]

        domain = input_url.split("/")[0]
        return domain

    def resolve_to_ip(input_url):
        try:
            return socket.gethostbyname(input_url)
        except socket.gaierror as e:
            add_log(f"Error resolving URL: {e}")
            return None

    def simulate_latest_version(service):
        latest_version = f"{service} {random.randint(1, 5)}.{random.randint(0, 9)}"
        search_query = f"nvd {service}"
        search_results = search(search_query, num_results=1)
        update_url = next(search_results, "https://google.com")
        return latest_version, update_url

    def run_scan(ip_or_url):
        domain = process_url(ip_or_url) 
        ip = resolve_to_ip(domain) if not domain.replace('.', '').isdigit() else domain
        if not ip:
            add_log("Invalid IP or URL.")
            return

        command = ["nmap", "-sV", "-T4", "-O", "-F", "--version-light", ip]
        if scan_type_var.get() == "deep":
            command.append("-A") 

        if command:
            def scan_task():
                try:
                    add_log(f"Scanning IP: {ip}...")
                    creationflags = subprocess.CREATE_NO_WINDOW if platform.system() == "Windows" else 0
                    result = subprocess.run(command, capture_output=True, text=True, check=True,creationflags=creationflags)
                    output = result.stdout
                    display_results(output, ip)
                except subprocess.CalledProcessError as e:
                    output = f"An error occurred: {e.stderr}"
                    display_results(output, ip)
                    add_log(f"Scan error: {e.stderr}")

            threading.Thread(target=scan_task).start()

    def display_results(output, ip):
        for widget in result_frame.winfo_children():
            widget.destroy()

        result_frame.grid_columnconfigure(0, weight=1) 
        result_frame.grid_columnconfigure(1, weight=1)
        result_frame.grid_columnconfigure(2, weight=2)
        result_frame.grid_columnconfigure(3, weight=4) 
        result_frame.grid_columnconfigure(4, weight=2) 
        result_frame.grid_columnconfigure(5, weight=1)  
        result_frame.grid_columnconfigure(6, weight=2) 

        headers = ["PORT", "STATE", "SERVICE", "VERSION", "STATUS", "UPDATE", "VULNERABILITY"]
        scan_data = {"IP": ip, "Results": []}

        for col, header in enumerate(headers):
            header_label = ctk.CTkLabel(result_frame, text=header, font=("Arial Rounded MT Bold", 13, "bold"))
            header_label.grid(row=0, column=col, padx=10, pady=5, sticky="w")

        row = 1
        lines = output.splitlines()
        for line in lines:
            if "/tcp" in line:
                parts = line.split()
                if len(parts) >= 3:
                    port = parts[0]
                    state = parts[1]
                    service = parts[2]
                    version = " ".join(parts[3:]) if len(parts) > 3 else ""
                    latest_version, update_url = simulate_latest_version(service)
                    flag = "⚠️ Outdated" if version and latest_version and version != latest_version else ""

                    ctk.CTkLabel(result_frame, text=port).grid(row=row, column=0, padx=10, pady=2, sticky="w")
                    ctk.CTkLabel(result_frame, text=state).grid(row=row, column=1, padx=10, pady=2, sticky="w")
                    ctk.CTkLabel(result_frame, text=service).grid(row=row, column=2, padx=10, pady=2, sticky="w")
                    ctk.CTkLabel(result_frame, text=version).grid(row=row, column=3, padx=10, pady=2, sticky="w")
                    

                    if flag:  # If outdated
                        flag_label = ctk.CTkButton(
                            result_frame,
                            text=flag,
                            fg_color="lightcoral", 
                            text_color="white",    
                            corner_radius=12,     
                            hover=False       
                        )
                        flag_label.grid(row=row, column=4, padx=10, pady=2, sticky="w")
                    else:
                        ctk.CTkLabel(result_frame, text="").grid(row=row, column=4, padx=10, pady=2, sticky="w")

                    


                    
                    def get_first_google_result(query, api_key=None):
                        """
                        Try SerpAPI first (if api_key provided), fall back to `googlesearch.search`.
                        Returns first result link or "No result found".
                        """

                        if api_key:
                            try:
                                url = "https://serpapi.com/search"
                                params = {
                                    "q": query,
                                    "hl": "en",
                                    "gl": "us",
                                    "api_key": api_key
                                }
                                response = requests.get(url, params=params, timeout=8)
                                response.raise_for_status()
                                results = response.json().get("organic_results", [])
                                if results:
                                    return results[0].get("link", "No result found")
                            except Exception:
                                pass


                        try:
                            gen = search(query, num_results=1)
                            return next(gen, "No result found")
                        except Exception:
                            return "No result found"
                    
                    def extract_cve_id_from_url(url):

                        if not url or url == "No result found":
                            return "No CVE ID found"

                        if "nvd.nist.gov/vuln/detail/" in url:
                            return url.rstrip("/").split("/")[-1].lower()

                        m = re.search(r"(CVE-\d{4}-\d+)", url, re.IGNORECASE)
                        if m:
                            return m.group(1).lower()
                        return "No CVE ID found"
                    
                    if flag:
                        api_key = "28b242dc377a1e2006cb7a886f3b7f4a9e381545ef7c7a7dbb3eed186f978210"
                        
                        vulnerability_url = "No result found"
                        update_url = "No result found"
                    
                        if "python" in version.lower():

                            update_url = "https://www.python.org/downloads/"
                            
                            py_version_match = re.search(r"Python ([\d\.]+)", version, re.IGNORECASE)
                            search_version = py_version_match.group(1) if py_version_match else version

                            vulnerability_query = f"site:nvd.nist.gov python \"{search_version}\" cve"
                            vulnerability_url = get_first_google_result(vulnerability_query, api_key)

                            if vulnerability_url == "No result found":
                                vulnerability_url = get_first_google_result(f"python \"{search_version}\" cve", api_key)
                        else:
                            cleaned_version = re.sub(r'\(.*\)', '', version).strip()
                            

                            service_term = service if service else ""
                            vulnerability_query = f"site:nvd.nist.gov {service_term} \"{cleaned_version}\" cve"
                            vulnerability_url = get_first_google_result(vulnerability_query, api_key)

                            if vulnerability_url == "No result found":
                                vulnerability_url = get_first_google_result(f"{service_term} \"{cleaned_version}\" cve", api_key)
    
                            update_query = f"{service_term} \"{cleaned_version}\" official download update"
                            update_url = get_first_google_result(update_query, api_key)
                            if update_url == "No result found":
                                update_url = get_first_google_result(f"{service_term} \"{cleaned_version}\" release", api_key)
                        
                        cve_id = extract_cve_id_from_url(vulnerability_url)
                        
                        if flag:
                            update_label = ctk.CTkButton(
                                result_frame,
                                text="Update" if update_url != "No result found" else "Update",
                                fg_color="limegreen" if update_url != "No result found" else "gray",
                                text_color="white",
                                corner_radius=12,
                                cursor="hand2",
                                command=lambda url=update_url: open_update_link(url) if url != "No result found" else None
                            )
                            update_label.grid(row=row, column=5, padx=1, pady=2, sticky="w")
    
                            vulnerability_label = ctk.CTkButton(
                                result_frame,
                                text=cve_id,
                                fg_color="limegreen" if cve_id != "No CVE ID found" else "gray",
                                text_color="white",
                                corner_radius=12,
                                cursor="hand2",
                                command=lambda url=vulnerability_url: open_update_link(url) if url != "No result found" else None
                            )
                            vulnerability_label.grid(row=row, column=6, padx=1, pady=2, sticky="w")
                        else:
                            ctk.CTkLabel(result_frame, text="").grid(row=row, column=5, padx=10, pady=2, sticky="w")
                            ctk.CTkLabel(result_frame, text="").grid(row=row, column=6, padx=10, pady=2, sticky="w")
                    
                    
                    
                    
                    
                    
                    
                    
                        if flag:
                            update_label = ctk.CTkButton(
                                result_frame,
                                text="Update",
                                fg_color="limegreen",
                            )
                        

                        if flag:
                            update_label = ctk.CTkButton(
                                result_frame,
                                text="Update",
                                fg_color="limegreen",
                                text_color="white",
                                corner_radius=12, 
                                cursor="hand2",
                                command=lambda: open_update_link(update_url)
                            )
                            update_label.grid(row=row, column=5, padx=1, pady=2, sticky="w")

                            vulnerability_label = ctk.CTkButton(
                                result_frame,
                                text=cve_id,
                                fg_color="limegreen",
                                text_color="white",
                                corner_radius=12, 
                                cursor="hand2",
                                command=lambda: open_update_link(vulnerability_url)
                            )
                            vulnerability_label.grid(row=row, column=6, padx=1, pady=2, sticky="w")
                        else:
                            ctk.CTkLabel(result_frame, text="").grid(row=row, column=5, padx=10, pady=2, sticky="w")
                            ctk.CTkLabel(result_frame, text="").grid(row=row, column=6, padx=10, pady=2, sticky="w")


                    scan_data["Results"].append({
                        "Port": port,
                        "State": state,
                        "Service": service,
                        "Version": version,
                        "Status": flag,
                        "Update URL": update_url if flag else "",
                        "Vulnerability URL": vulnerability_url if flag else "",
                    })
                    row += 1






                    
                    def save_results_as_pdf(scan_data, filename="scan_results.pdf"):
                        desktop_path = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop')
                        file_path = os.path.join(desktop_path, filename)
                        
                        doc = SimpleDocTemplate(file_path, pagesize=letter)
                        elements = []

                        styles = getSampleStyleSheet()
                        styleN = styles['Normal']
                        styleLink = styles['Normal']
                        styleLink.textColor = colors.blue

                        title = ["Scan Results"]
                        elements.append(Table([title], colWidths=[500]))


                        ip_info = [[f"IP: {scan_data['IP']}"]]
                        elements.append(Table(ip_info, colWidths=[500]))

                        header = ["PORT", "STATE", "SERVICE", "VERSION", "STATUS", "CHECK"]
                        data = [header]

                        for result in scan_data["Results"]:
                            update_url = result["Update URL"]
                            if update_url:
                                update_url = Paragraph(
                                f'<a href="{update_url}" color="blue">Update</a>',
                                styleLink
                                )
                            else:
                                update_url = ""
                                
                            row = [
                                result["Port"],
                                result["State"],
                                result["Service"],
                                result["Version"],
                                result["Status"],
                                update_url  
                            ]
                            data.append(row)
                            
                        font_path = dust_folder/"arialroundedmtbold.ttf"
                        pdfmetrics.registerFont(TTFont("ArialRoundedMTBold", font_path))
                        
                        pdfmetrics.registerFont(TTFont("ArialRoundedMTBold", str(font_path)))



                        table = Table(data, colWidths=[80, 50, 50, 170, 100, 50])
                        table.setStyle(TableStyle([
                            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                            ('FONTNAME', (0, 0), (-1, 0), 'ArialRoundedMTBold'),
                            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                            ('GRID', (0, 0), (-1, -1), 1, colors.black),
                        ]))
                        elements.append(table)

                        doc.build(elements)
                        messagebox.showinfo("Scan Condition", "Scan Completed Successfully.")
                        add_log("Scan completed successfully.")
                        messagebox.showinfo("PDF Saved", f"Scan results saved as PDF on Desktop.")
                        add_log("Scan results saved as PDF on Desktop.")
                        
                        recipient_email = recipient_email_entry.get()

                        send_pdf_via_elastic_email(file_path, recipient_email)

                        
                        
                        
                        
                    def send_pdf_via_elastic_email(pdf_path, recipient_email):
                        import requests
                        import base64
                        import os
                        
                        def validate_email(email):
                            api_key = "c224a82e-82fb-4464-8f9f-17ad4fc8842d"
                            url = f"https://api.mails.so/v1/validate?email={email}"
                            headers = {"x-mails-api-key": api_key}
                            
                            try:
                                response = requests.get(url, headers=headers)
                                response.raise_for_status()
                                validation_data = response.json()
                                
                                if validation_data.get("status") == "valid":
                                    return True, "Email is valid"
                                else:
                                    reason = validation_data.get("reason", "Unknown reason")
                                    return False, f"Invalid email: {reason}"
                                    
                            except Exception as e:
                                return False, f"Validation error: {str(e)}"
                    
                        is_valid, validation_msg = validate_email(recipient_email)
                        if not is_valid:
                            messagebox.showerror("Email Validation Failed", validation_msg)
                            add_log(f"Email validation failed: {validation_msg}")
                            return
                    
                        api_key = "c224a82e-82fb-4464-8f9f-17ad4fc8842d"  
                        sender_email = "colabddsdf@gmail.com"  
                        
                        with open(pdf_path, "rb") as pdf_file:
                            pdf_data = base64.b64encode(pdf_file.read()).decode("utf-8")
                        
                        url = "https://api.elasticemail.com/v2/email/send"
                        payload = {
                            "apikey": api_key,
                            "from": sender_email,
                            "to": recipient_email,
                            "subject": "Scan Results PDF",
                            "bodyText": "Please find attached the scan results PDF.",
                            "attachments": {
                                os.path.basename(pdf_path): {
                                    "content": pdf_data,
                                    "contentType": "application/pdf"
                                }
                            }
                        }
                        
                        try:
                            response = requests.post(url, data=payload)
                            response_data = response.json()
                            
                            if response_data.get('success', False):
                                messagebox.showinfo("Email Sent", "Email sent successfully!")
                                add_log("Email sent successfully via Elastic Email")
                            else:
                                error = response_data.get('error', 'Unknown error')
                                raise Exception(f"Elastic Email error: {error}")
                                
                        except Exception as e:
                            messagebox.showerror("Email Error", f"Failed to send email: {e}")
                    
                    
                    
        
        
        db.reference("scan_results/last_scan").set(scan_data)
        
        save_results_as_pdf(scan_data)


    def open_update_link(url):
        webbrowser.open(url)


    

    scan_icon = Image.open(sources_folder/"257-2572350_search-icon-search-icon-png-orange-fotor-bg-remover-20241224111032-fotor-bg-remover-20241224111612.png")
    scan_icon = scan_icon.resize((29, 25))  
    scan_icon = ImageTk.PhotoImage(scan_icon)

    scan_button = ctk.CTkButton(master=main_frame, text="Scan", corner_radius=12,
    fg_color="transparent",
    hover_color="#C850C0",
    border_color="#FFCC70",
    border_width=2,
    image=scan_icon, 
    compound="right",
    font=("Arial Rounded MT Bold", 13, "bold"),
    command=lambda: run_scan(url_entry.get()))
    scan_button.grid(row=3, column=1, padx=(10, 20), pady=(10, 20), sticky="w")
    
    
    def listener(event):
        if event.data:
            ip_or_url = event.data
            last_scan_ref = db.reference("scan_results/last_scan/IP").get()

            domain = process_url(ip_or_url)
            ip = resolve_to_ip(domain) if not domain.replace('.', '').isdigit() else domain
            if not ip:
                add_log(f"Failed to resolve URL: {ip_or_url}")
                return

            if 1==1:
                add_log("welcome to me scaner")
            if 1==1:
                answer = messagebox.askyesno("New Scan Request", f"Do you want to run the scan for {ip_or_url} (IP: {ip})?")
                if answer:
                    add_log(f"New scan request for IP: {ip}")
                    run_scan(ip)
                else:
                    add_log("User declined the new scan request.")
        else:
            add_log("No valid URL found for scanning.")

    db.reference("new_scan").listen(listener)

app.mainloop()
