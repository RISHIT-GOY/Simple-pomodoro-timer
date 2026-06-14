from tkinter import *

window = Tk()
window.title("Pomodoro Timer")
window.geometry("360x320")
window.configure(bg="#121212")
window.resizable(False, False)

work_time = 25 * 60  # 25 minutes in seconds
break_time = 5 * 60  # 5 minutes in seconds

time_remaining = work_time
current_phase = "Work"
timer_running = False
paused = False


def format_time(seconds):
    mins, secs = divmod(seconds, 60)
    return f"{mins:02d}:{secs:02d}"


def update_timer():
    global time_remaining, current_phase, timer_running, paused
    if not timer_running or paused:
        return

    timer_label.config(text=format_time(time_remaining))
    phase_label.config(text=f"{current_phase} Session")

    if time_remaining > 0:
        time_remaining -= 1
        window.after(1000, update_timer)
    else:
        if current_phase == "Work":
            current_phase = "Break"
            time_remaining = break_time
        else:
            current_phase = "Work"
            time_remaining = work_time
        update_timer()


def start_timer():
    global timer_running, paused, current_phase, time_remaining
    timer_running = True
    paused = False
    current_phase = "Work"
    time_remaining = work_time
    pause_button.config(text="Pause", state="normal")
    start_button.config(text="Restart")
    update_timer()


def pause_resume_timer():
    global paused, timer_running
    if not timer_running:
        return

    paused = not paused
    pause_button.config(text="Resume" if paused else "Pause")
    if not paused:
        update_timer()


frame = Frame(window, bg="#121212", padx=20, pady=20)
frame.pack(expand=True, fill=BOTH)

title_label = Label(frame, text="Pomodoro Timer", font=("Segoe UI Semibold", 20), bg="#121212", fg="#F8FAFC")
title_label.pack(anchor="w")

phase_label = Label(frame, text="Work Session", font=("Segoe UI", 11), bg="#121212", fg="#94A3B8")
phase_label.pack(anchor="w", pady=(6, 16))

timer_label = Label(frame, text=format_time(work_time), font=("Segoe UI", 48, "bold"), bg="#121212", fg="#FFFFFF")
timer_label.pack(pady=(0, 24))

button_frame = Frame(frame, bg="#121212")
button_frame.pack(fill=X)

button_style = {
    "bd": 0,
    "relief": "flat",
    "bg": "#1F2937",
    "fg": "#F8FAFC",
    "activebackground": "#374151",
    "activeforeground": "#F8FAFC",
    "font": ("Segoe UI", 11),
    "cursor": "hand2",
    "width": 14,
    "height": 1,
}

start_button = Button(button_frame, text="Start Timer", command=start_timer, **button_style)
start_button.pack(side=LEFT, expand=True, padx=(0, 8))

pause_button = Button(button_frame, text="Pause", command=pause_resume_timer, state="disabled", **button_style)
pause_button.pack(side=LEFT, expand=True)

footer_label = Label(frame, text="Focus for 25 minutes, then take a 5-minute break.", font=("Segoe UI", 9), bg="#121212", fg="#94A3B8")
footer_label.pack(anchor="w", pady=(20, 0))

window.mainloop()
