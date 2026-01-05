# # backend = ['Muhammadqodir' ,'Muhammadqodir' , 'Sardor' ,'Muhammadqodir']

# # for i in backend:

# #     resposn = input(f"Uyga vazifa bormi {i} ? : ")

# #     if resposn == "Ha":
# #         print("Juda soz!")
# #     elif resposn == "Yo'q":
# #         print("Yaxshi emas!")
# #     else:
# #         print( f"Nega aldaysan {i} sen aldaysan ku {i}?")




import tkinter as tk
from tkinter import ttk, messagebox
import threading

# ================== DATABASE ==================
USERNAME_DB = "admin"
PASSWORD_DB = "1234"

# ================== GLOBAL ==================
current_question = 1
true_response = 0
false_response = 0
selected_multiplier = 2
score = 0
time_left = 15
timer_id = None

# ================== MAIN WINDOW ==================
root = tk.Tk()
root.title("Matematika Test Ilovasi")
root.geometry("400x600")
root.configure(bg="#2e2e3e")

# ================== STYLES ==================
style = ttk.Style()
style.theme_use("clam")
style.configure(
    "TButton",
    font=("Comic Sans MS", 16),
    padding=10,
    background="#4CAF50",
    foreground="white"
)
style.configure(
    "TProgressbar",
    thickness=25
)

# ================== LOGIN FRAME ==================
login_frame = tk.Frame(root, bg="#2e2e3e")
login_frame.pack(expand=True)

tk.Label(
    login_frame, text="🔐 Login",
    font=("Comic Sans MS", 24, "bold"),
    fg="white", bg="#2e2e3e"
).pack(pady=20)

username_entry = ttk.Entry(login_frame, font=("Comic Sans MS", 14))
username_entry.pack(pady=10)

password_entry = ttk.Entry(login_frame, font=("Comic Sans MS", 14), show="*")
password_entry.pack(pady=10)

def login():
    if username_entry.get() == USERNAME_DB and password_entry.get() == PASSWORD_DB:
        login_frame.pack_forget()
        menu_frame.pack(expand=True)
    else:
        messagebox.showerror("Xatolik", "Username yoki parol noto‘g‘ri!")

ttk.Button(login_frame, text="Kirish", command=login).pack(pady=20)

# ================== MENU FRAME ==================
menu_frame = tk.Frame(root, bg="#2e2e3e")

tk.Label(
    menu_frame, text="📚 Karrani tanlang",
    font=("Comic Sans MS", 20, "bold"),
    fg="white", bg="#2e2e3e"
).pack(pady=20)

multiplier_box = ttk.Combobox(
    menu_frame, values=[2,3,4,5,6,7,8,9,10],
    font=("Comic Sans MS", 14), state="readonly"
)
multiplier_box.current(0)
multiplier_box.pack(pady=10)

def start_test():
    global selected_multiplier, current_question, true_response, false_response, score
    selected_multiplier = int(multiplier_box.get())
    current_question = 1
    true_response = 0
    false_response = 0
    score = 0
    progress['value'] = 0
    menu_frame.pack_forget()
    test_frame.pack(expand=True)
    show_question()

ttk.Button(menu_frame, text="Boshlash", command=start_test).pack(pady=20)

# ================== TEST FRAME ==================
test_frame = tk.Frame(root, bg="#2e2e3e")



question_label = tk.Label(
    test_frame, text="",
    font=("Comic Sans MS", 26, "bold"),
    fg="white", bg="#2e2e3e"
)
question_label.pack(pady=20)

answer_entry = ttk.Entry(test_frame, font=("Comic Sans MS", 18))
answer_entry.pack(pady=10)

progress = ttk.Progressbar(
    test_frame, maximum=10, length=350
)
progress.pack(pady=20)

score_label = tk.Label(
    test_frame, text="Ball: 0",
    font=("Comic Sans MS", 18, "bold"),
    fg="yellow", bg="#2e2e3e"
)
score_label.pack(pady=10)

timer_label = tk.Label(
    test_frame, text="Vaqt: 15",
    font=("Comic Sans MS", 18, "bold"),
    fg="red", bg="#2e2e3e"
)
timer_label.pack(pady=10)

def show_question():
    global time_left, timer_id
    question_label.config(
        text=f"{selected_multiplier} × {current_question} = ?"
    )
    answer_entry.delete(0, tk.END)
    time_left = 15
    timer_label.config(text=f"Vaqt: {time_left}")
    countdown()

def countdown():
    global time_left, timer_id
    if time_left > 0:
        timer_label.config(text=f"Vaqt: {time_left}")
        time_left -= 1
        timer_id = root.after(1000, countdown)
    else:
        messagebox.showinfo("Vaqt tugadi!", "Vaqt tugadi! Javob noto‘g‘ri hisoblanadi.")
        handle_answer(None)  # Noto‘g‘ri javob bilan davom et

def handle_answer(event):
    check_answer()

def check_answer():
    global current_question, true_response, false_response, score, timer_id

    if timer_id:
        root.after_cancel(timer_id)

    try:
        answer = int(answer_entry.get())
    except ValueError:
        answer = None

    if answer == selected_multiplier * current_question:
        true_response += 1
        score += 10
        question_label.config(fg="green")
    else:
        false_response += 1
        question_label.config(fg="red")

    score_label.config(text=f"Ball: {score}")

    current_question += 1
    progress['value'] = current_question - 1

    root.after(500, next_question_animation)  # qisqa animatsiya effekti

def next_question_animation():
    question_label.config(fg="white")
    if current_question > 10:
        finish_test()
    else:
        show_question()

ttk.Button(test_frame, text="Tekshirish", command=check_answer).pack(pady=20)
answer_entry.bind("<Return>", handle_answer)

# ================== RESULT ==================
def finish_test():
    test_frame.pack_forget()
    messagebox.showinfo(
        "Natija",
        f"✅ To‘g‘ri javoblar: {true_response}\n"
        f"❌ Noto‘g‘ri javoblar: {false_response}\n"
        f"🏆 Ballingiz: {score}"
    )
    menu_frame.pack(expand=True)

root.mainloop()

# import tkinter as tk
# from tkinter import ttk, messagebox

# # Ranglar palitrasi
# BG_COLOR = "#1e1e2e"      # To'q fon
# CARD_COLOR = "#2b2b3b"    # Kartochka foni
# ACCENT_COLOR = "#7aa2f7"  # Moviy urg'u
# TEXT_COLOR = "#c0caf5"    # Matn rangi
# SUCCESS_COLOR = "#9ece6a" # Yashil
# ERROR_COLOR = "#f7768e"   # Qizil

# class MathQuizApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("Modern Matematika Testi")
#         self.root.geometry("450x650")
#         self.root.configure(bg=BG_COLOR)
        
#         self.current_question = 1
#         self.true_response = 0
#         self.false_response = 0
#         self.score = 0
#         self.time_left = 15
#         self.timer_id = None
#         self.selected_multiplier = 2

#         self.setup_styles()
#         self.show_login()

#     def setup_styles(self):
#         style = ttk.Style()
#         style.theme_use("clam")
        
#         # Entry va Button uchun zamonaviy uslublar
#         style.configure("TEntry", fieldbackground=CARD_COLOR, foreground="white", borderwidth=0)
#         style.configure("Modern.TButton", 
#                         font=("Segoe UI", 12, "bold"), 
#                         background=ACCENT_COLOR, 
#                         foreground="white",
#                         borderwidth=0,
#                         padding=10)
#         style.map("Modern.TButton", background=[("active", "#5a82d7")])
        
#         style.configure("Modern.TProgressbar", 
#                         troughcolor=CARD_COLOR, 
#                         background=ACCENT_COLOR, 
#                         thickness=15)

#     def clear_screen(self):
#         for widget in self.root.winfo_children():
#             widget.destroy()

#     # ================== LOGIN EKRANI ==================
#     def show_login(self):
#         self.clear_screen()
#         frame = tk.Frame(self.root, bg=BG_COLOR)
#         frame.place(relx=0.5, rely=0.5, anchor="center")

#         tk.Label(frame, text="Xush Kelibsiz", font=("Segoe UI", 24, "bold"), fg="white", bg=BG_COLOR).pack(pady=10)
#         tk.Label(frame, text="Tizimga kiring", font=("Segoe UI", 10), fg="#565f89", bg=BG_COLOR).pack(pady=5)

#         self.username_entry = self.create_input(frame, "Foydalanuvchi nomi")
#         self.password_entry = self.create_input(frame, "Parol", show="*")

#         ttk.Button(frame, text="KIRISH", style="Modern.TButton", command=self.login_logic).pack(pady=30, fill="x")

#     def create_input(self, parent, placeholder, show=""):
#         tk.Label(parent, text=placeholder, fg=TEXT_COLOR, bg=BG_COLOR, font=("Segoe UI", 10)).pack(anchor="w", padx=5)
#         entry = tk.Entry(parent, font=("Segoe UI", 14), bg=CARD_COLOR, fg="white", insertbackground="white", bd=0, show=show)
#         entry.pack(pady=(5, 15), ipady=8, ipadx=10)
#         return entry

#     def login_logic(self):
#         if self.username_entry.get() == "admin" and self.password_entry.get() == "1234":
#             self.show_menu()
#         else:
#             messagebox.showerror("Xatolik", "Username yoki parol noto‘g‘ri!")

#     # ================== MENU EKRANI ==================
#     def show_menu(self):
#         self.clear_screen()
#         frame = tk.Frame(self.root, bg=BG_COLOR)
#         frame.place(relx=0.5, rely=0.5, anchor="center")

#         tk.Label(frame, text="Karrani tanlang", font=("Segoe UI", 20, "bold"), fg="white", bg=BG_COLOR).pack(pady=20)
        
#         self.mult_var = tk.IntVar(value=2)
#         combo = ttk.Combobox(frame, textvariable=self.mult_var, values=list(range(2, 11)), state="readonly", font=("Segoe UI", 14))
#         combo.pack(pady=10, ipady=5)

#         ttk.Button(frame, text="TESTNI BOSHLASH", style="Modern.TButton", command=self.start_test).pack(pady=30)

#     # ================== TEST EKRANI ==================
#     def start_test(self):
#         self.selected_multiplier = self.mult_var.get()
#         self.current_question = 1
#         self.score = 0
#         self.true_response = 0
#         self.false_response = 0
#         self.show_test_ui()
#         self.next_question()

#     def show_test_ui(self):
#         self.clear_screen()
        
#         # Header (Ball va Savol raqami)
#         header = tk.Frame(self.root, bg=CARD_COLOR, height=60)
#         header.pack(fill="x")
        
#         self.score_label = tk.Label(header, text=f"Ball: {self.score}", fg=SUCCESS_COLOR, bg=CARD_COLOR, font=("Segoe UI", 12, "bold"))
#         self.score_label.pack(side="left", padx=20)
        
#         self.timer_label = tk.Label(header, text="Vaqt: 15", fg=ERROR_COLOR, bg=CARD_COLOR, font=("Segoe UI", 12, "bold"))
#         self.timer_label.pack(side="right", padx=20)

#         # Progress bar
#         self.progress = ttk.Progressbar(self.root, style="Modern.TProgressbar", maximum=10)
#         self.progress.pack(fill="x", padx=20, pady=20)

#         # Savol maydoni
#         self.q_label = tk.Label(self.root, text="", font=("Segoe UI", 40, "bold"), fg="white", bg=BG_COLOR)
#         self.q_label.pack(pady=40)

#         self.ans_entry = tk.Entry(self.root, font=("Segoe UI", 24, "bold"), justify="center", bg=CARD_COLOR, fg="white", bd=0, insertbackground="white")
#         self.ans_entry.pack(pady=10, ipady=10, padx=50, fill="x")
#         self.ans_entry.bind("<Return>", lambda e: self.check_answer())
#         self.ans_entry.focus_set()

#         ttk.Button(self.root, text="TEKSHIRISH", style="Modern.TButton", command=self.check_answer).pack(pady=40, padx=50, fill="x")

#     def next_question(self):
#         if self.current_question > 10:
#             self.finish_test()
#             return

#         self.time_left = 15
#         self.q_label.config(text=f"{self.selected_multiplier} × {self.current_question}", fg="white")
#         self.ans_entry.delete(0, tk.END)
#         self.update_timer()

#     def update_timer(self):
#         if self.time_left >= 0:
#             self.timer_label.config(text=f"Vaqt: {self.time_left}")
#             self.time_left -= 1
#             self.timer_id = self.root.after(1000, self.update_timer)
#         else:
#             self.check_answer(timeout=True)

#     def check_answer(self, timeout=False):
#         if self.timer_id:
#             self.root.after_cancel(self.timer_id)

#         correct_ans = self.selected_multiplier * self.current_question
        
#         try:
#             user_ans = int(self.ans_entry.get()) if not timeout else -1
#         except:
#             user_ans = -1

#         if user_ans == correct_ans:
#             self.score += 10
#             self.true_response += 1
#             self.q_label.config(fg=SUCCESS_COLOR)
#         else:
#             self.false_response += 1
#             self.q_label.config(fg=ERROR_COLOR)

#         self.score_label.config(text=f"Ball: {self.score}")
#         self.current_question += 1
#         self.progress['value'] = self.current_question - 1
        
#         # Keyingi savolga o'tish (biroz kutish bilan)
#         self.root.after(600, self.next_question)

#     def finish_test(self):
#         messagebox.showinfo("Natija", f"Test yakunlandi!\n\nTo'g'ri: {self.true_response}\nNoto'g'ri: {self.false_response}\nUmumiy ball: {self.score}")
#         self.show_menu()

# if __name__ == "__main__":
#     root = tk.Tk()
#     app = MathQuizApp(root)
#     root.mainloop()