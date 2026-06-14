from tkinter import *
from tkinter import messagebox
from pytubefix import YouTube, Playlist
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
download_dir = os.path.join(script_dir, "Videos")

os.makedirs(download_dir, exist_ok=True)

def audio_download(pl_vid, url):
    if pl_vid == "playlist":
        pl = Playlist(url)
        for link in pl.video_urls:
            yt = YouTube(link)
            yd = yt.streams.get_audio_only()
            yd.download(download_dir)
    elif pl_vid == "watch":
        yt = YouTube(url)
        yd = yt.streams.get_audio_only()
        yd.download(download_dir)

def video_download(pl_vid, url):
    if pl_vid == "playlist":
        pl = Playlist(url)
        for link in pl.video_urls:
            yt = YouTube(link)
            yd = yt.streams.get_highest_resolution()
            yd.download(download_dir)
    elif pl_vid == "watch":
        yt = YouTube(url)
        yd = yt.streams.get_highest_resolution()
        yd.download(download_dir)

def download():
    new_link = str(link_entry.get())
    selected_choice = selected_option.get()
    playlist = "playlist"
    single_vid = "watch"
    download_yn = messagebox.askyesno(title="Confirmation", message="Do you want to download this video/videos?")
    if download_yn:
        link_entry.delete(0, END)
        if playlist in new_link:
            if selected_choice == "Audio":
                audio_download(playlist, new_link)
            elif selected_choice == "Video":
                video_download(playlist, new_link)
            messagebox.showinfo(title="Done", message="Downloaded successfully.")
        elif single_vid in new_link:
            if selected_choice == "Audio":
                audio_download(single_vid, new_link)
            elif selected_choice == "Video":
                video_download(single_vid, new_link)
            messagebox.showinfo(title="Done", message="Downloaded successfully.")
            download_button.config(state="active", text="Download")
        elif playlist and single_vid not in new_link:
            messagebox.showerror(title="Error", message="Please input a valid video/video link.")
    else:
        pass

# main window

window = Tk()
window.title("YouTube Video Downloader")
window.config(padx=20, pady=20)

# logo

canvas = Canvas(width=350, height=210)

try:
    logo = PhotoImage(file=os.path.join(script_dir, "logo.png"))
    canvas.create_image(175, 120, image=logo)
except TclError:
    print("Warning: logo.png not found. Skipping image.")

canvas.grid(row = 0, column = 1)

# labels

title_label = Label(text="Youtube Video Downloader", font=("Arial", 20, "bold"))
link_label = Label(text="Insert Playlist/Video Link Here:", font=("Arial", 10, "bold"))

title_label.grid(row = 1, column = 1)
link_label.grid(row = 2, column = 0)

# entries

link_entry = Entry(width=60)
link_entry.focus()
link_entry.grid(row = 2, column = 1)

# button
download_button = Button(width=44, text="Download", font=("Arial", 10, "bold"), command=download)

download_button.grid(row = 3, column = 1)

# radio buttons
selected_option = StringVar()
selected_option.set("Audio")
audio_button = Radiobutton(text="Audio", variable=selected_option, value="Audio", font=("Arial", 10))
video_button = Radiobutton(text="Video", variable=selected_option, value="Video", font=("Arial", 10))

audio_button.grid(row = 2, column = 2)
video_button.grid(row = 3, column = 2)

window.mainloop()