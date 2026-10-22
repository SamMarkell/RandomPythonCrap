import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import random
import json
import os


class PhoneSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Phone")
        self.root.geometry("400x700")
        self.root.resizable(False, False)
        self.call_history = []
        self.phone_number = "(208) 555-1234"
        self.pin = "1234"
        self.load_settings()
        self.default_bg = self.root.cget("bg")

        self.contacts = {
            "Mom": "(208) 555-1001",
            "Dad": "(208) 555-1002",
            "Best Friend": "(208) 555-1003",
            "Pizza Place": "(208) 555-1234",
            "Unknown Number": "(208) 555-9999",
            "Work": "(208) 555-2000",
            "Doctor": "(208) 555-3000",
            "Bank": "(208) 555-4000",
            "School": "(208) 555-5000",
            "Gym": "(208) 555-6000",
            "Neighbor": "(208) 555-7000",
            "Brother": "(208) 555-8000",
            "Sister": "(208) 555-9000",
            "Grandma": "(208) 555-1010",
            "Grandpa": "(208) 555-2020",
            "Cousin": "(208) 555-3030",
            "Aunt": "(208) 555-4040",
            "Uncle": "(208) 555-5050",
            "The President": "(208) 555-6060",
            "The Queen": "(208) 555-7070",
            "The Prime Minister": "(208) 555-8080",
            "The Mayor": "(208) 555-9090",
            "The Governor": "(208) 555-1111",
            "The Senator": "(208) 555-2222",
        }

        self.messages = {
            "Mom": [],
            "Dad": [],
            "Best Friend": [],
            "The President": [],
            "Work": [],
            "Doctor": [],
            "Bank": [],
            "School": [],
            "Gym": [],
            "Neighbor": [],
            "Brother": [],
            "Sister": [],
            "Grandma": [],

        }

        self.notes_text = ""

        self.show_lock_screen()

        self.schedule_incoming_call()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # ---------------- LOCK SCREEN ----------------

    def show_lock_screen(self):
        self.clear_screen()

        frame = tk.Frame(self.root, bg="black")
        frame.pack(fill="both", expand=True)

        def show_lock_screen(self):

            self.root.configure(
                bg=self.default_bg
            )

            self.clear_screen()

            frame = tk.Frame(
                self.root,
                bg="black"
            )

        tk.Label(
            frame,
            text=datetime.now().strftime("%H:%M"),
            font=("Arial", 40),
            fg="white",
            bg="black"
        ).pack(pady=60)

        self.pin_entry = tk.Entry(
            frame,
            show="*",
            font=("Arial", 20),
            justify="center"
        )
        self.pin_entry.pack(pady=20)

        tk.Button(
            frame,
            text="Unlock",
            font=("Arial", 14),
            command=self.unlock
        ).pack(pady=20)

        tk.Label(
            frame,
            text=self.phone_number,
            fg="white",
            bg="black",
            font=("Arial", 12)
        ).pack()


    def unlock(self):
        if self.pin_entry.get() == self.pin:
            self.show_home_screen()
        else:
            messagebox.showerror("Error", "Wrong PIN")

    # ---------------- HOME SCREEN ----------------

    def show_home_screen(self):
        self.clear_screen()

        top = tk.Frame(self.root, bg="gray")
        top.pack(fill="x")

        tk.Label(
            top,
            text=datetime.now().strftime("%H:%M"),
            fg="white",
            bg="gray",
            font=("Arial", 16)
        ).pack(pady=10)

        apps = tk.Frame(self.root)
        apps.pack(expand=True)

        app_data = [
            ("Calculator", self.open_calculator),
            ("Notes", self.open_notes),
            ("Clock", self.open_clock),
            ("Dialer", self.open_dialer),
            ("Settings", self.open_settings),
            ("Messages", self.open_messages),
        ]

        tk.Button(
            self.root,
            text="⏻ Power Off",
            bg="red",
            fg="white",
            font=("Arial", 12),
            height=2,
            command=self.shutdown_phone
        ).pack(
            fill="x",
            padx=10,
            pady=10
        )


        row = 0
        col = 0

        for name, command in app_data:
            btn = tk.Button(
                apps,
                text=name,
                width=12,
                height=5,
                command=command
            )
            btn.grid(row=row, column=col, padx=10, pady=10)

            col += 1
            if col == 2:
                col = 0
                row += 1

    # ---------------- CALCULATOR ----------------

    def open_calculator(self):
        self.clear_screen()
        self.add_home_button()

        expression = tk.StringVar()

        entry = tk.Entry(
            self.root,
            textvariable=expression,
            justify="right",
            font=("Arial", 24)
        )
        entry.pack(fill="x", padx=10, pady=10)

        def press(value):
            expression.set(expression.get() + str(value))

        def calculate():
            try:
                expression.set(str(eval(expression.get())))
            except:
                expression.set("Error")

        def clear():
            expression.set("")

        buttons = [
            "7","8","9","/",
            "4","5","6","*",
            "1","2","3","-",
            "0",".","=","+"
        ]

        frame = tk.Frame(self.root)
        frame.pack()

        r = 0
        c = 0

        for b in buttons:
            if b == "=":
                cmd = calculate
            else:
                cmd = lambda x=b: press(x)

            tk.Button(
                frame,
                text=b,
                width=8,
                height=3,
                command=cmd
            ).grid(row=r, column=c)

            c += 1
            if c > 3:
                c = 0
                r += 1

        tk.Button(
            self.root,
            text="Clear",
            command=clear
        ).pack(fill="x")

        # tk.Button(
        #     self.root,
        #     text="Home",
        #     height=3,
        #     command=self.show_home_screen
        # ).pack(fill="x")

    # ---------------- NOTES ----------------

    def open_notes(self):
        self.clear_screen()
        self.add_home_button()

        text = tk.Text(self.root, font=("Arial", 12))
        text.pack(fill="both", expand=True)

        text.insert("1.0", self.notes_text)

        def save_note():
            self.notes_text = text.get("1.0", "end")
            messagebox.showinfo("Saved", "Notes saved")

        tk.Button(
            self.root,
            text="Save",
            command=save_note
        ).pack(fill="x")

        # tk.Button(
        #     self.root,
        #     text="Home",
        #     height=3,
        #     command=self.show_home_screen
        # ).pack(fill="x")

    # ---------------- CLOCK ----------------

    def open_clock(self):
        self.clear_screen()
        self.add_home_button()

        label = tk.Label(
            self.root,
            font=("Arial", 40)
        )
        label.pack(expand=True)

        def update():
            label.config(
                text=datetime.now().strftime("%H:%M:%S")
            )
            self.root.after(1000, update)

        update()

        # tk.Button(
        #     self.root,
        #     text="Home",
        #     height=3,
        #     command=self.show_home_screen
        # ).pack(fill="x")

    # ---------------- SETTINGS ----------------

    def open_settings(self):

        self.clear_screen()
        self.add_home_button()

        tk.Label(
            self.root,
            text="Settings",
            font=("Arial", 24)
        ).pack(pady=20)

        # Current phone number
        tk.Label(
            self.root,
            text=f"Phone Number: {self.phone_number}"
        ).pack(pady=5)

        # PIN section
        tk.Label(
            self.root,
            text="Change PIN",
            font=("Arial", 16)
        ).pack(pady=10)

        old_pin_var = tk.StringVar()
        new_pin_var = tk.StringVar()

        tk.Label(
            self.root,
            text="Current PIN"
        ).pack()

        tk.Entry(
            self.root,
            textvariable=old_pin_var,
            show="*"
        ).pack(pady=5)

        tk.Label(
            self.root,
            text="New PIN"
        ).pack()

        tk.Entry(
            self.root,
            textvariable=new_pin_var,
            show="*"
        ).pack(pady=5)

        def save_pin():

            current_pin = old_pin_var.get()
            new_pin = new_pin_var.get()

            if current_pin != self.pin:
                messagebox.showerror(
                    "Error",
                    "Incorrect current PIN."
                )
                return

            if not new_pin.isdigit():
                messagebox.showerror(
                    "Error",
                    "PIN must contain only numbers."
                )
                return

            if len(new_pin) < 4:
                messagebox.showerror(
                    "Error",
                    "PIN must be at least 4 digits."
                )
                return

            self.pin = new_pin
            self.save_settings()

            messagebox.showinfo(
                "Success",
                "PIN changed successfully."
            )

        tk.Button(
            self.root,
            text="Save PIN",
            height=2,
            command=save_pin
        ).pack(pady=10)

        tk.Button(
            self.root,
            text="Lock Phone",
            height=2,
            command=self.show_lock_screen
        ).pack(fill="x", padx=10, pady=5)

        # tk.Button(
        #     self.root,
        #     text="Home",
        #     height=2,
        #     command=self.show_home_screen
        # ).pack(fill="x", padx=10, pady=5)

    # ---------------- DIALER ----------------

    def open_dialer(self):
        self.clear_screen()
        self.add_home_button()

        self.current_number = tk.StringVar()

        tk.Label(
            self.root,
            text=f"My Number: {self.phone_number}",
            font=("Arial", 10)
        ).pack()

        tk.Label(
            self.root,
            text="Phone Dialer",
            font=("Arial", 24)
        ).pack(pady=10)

        tk.Entry(
            self.root,
            textvariable=self.current_number,
            font=("Arial", 20),
            justify="center"
        ).pack(fill="x", padx=10, pady=10)

        keypad = tk.Frame(self.root)
        keypad.pack()

        numbers = [
            "1", "2", "3",
            "4", "5", "6",
            "7", "8", "9",
            "*", "0", "#"
        ]

        def press(num):
                self.current_number.set(
                    self.current_number.get() + num
                )

                row = 0
                col = 0

                for n in numbers:
                    tk.Button(
                        keypad,
                        text=n,
                        width=8,
                        height=3,
                        command=lambda x=n: press(x)
                    ).grid(row=row, column=col)

                    col += 1

                    if col == 3:
                        col = 0
                        row += 1

        def backspace():
            num = self.current_number.get()
            self.current_number.set(num[:-1])

        tk.Button(
            self.root,
            text="Delete",
            command=backspace
        ).pack(fill="x", pady=5)

        tk.Button(
            self.root,
            text="Call",
            bg="green",
            fg="white",
            command=self.make_call
        ).pack(fill="x", pady=5)

        # tk.Button(
        #     self.root,
        #     text="Home",
        #     height=3,
        #     command=self.show_home_screen
        # ).pack(fill="x", pady=5)

    def make_call(self):

        number = self.current_number.get()
        

        if not number:
            messagebox.showwarning(
                "No Number",
                "Enter a phone number first."
            )
            return

        self.call_history.append(number)

        call_window = tk.Toplevel(self.root)
        call_window.title("Calling")
        call_window.geometry("300x400")

        tk.Label(
                call_window,
                text=f"Calling\n{number}",
                font=("Arial", 20)
            ).pack(pady=40)

        timer_label = tk.Label(
            call_window,
            text="00:00",
            font=("Arial", 28)
        )

        tk.Label(
            call_window,
            text=f"Calling {number}\nFrom {self.phone_number}",
            font=("Arial", 16)
        ).pack(pady=20)
        timer_label.pack()

        seconds = 0

        self.call_seconds = 0

        def update_timer():

            mins = self.call_seconds // 60
            secs = self.call_seconds % 60

            timer_label.config(
                text=f"{mins:02}:{secs:02}"
            )

            self.call_seconds += 1

            if call_window.winfo_exists():
                call_window.after(
                    1000,
                    update_timer
                )

        update_timer()


        tk.Button(
            call_window,
            text="End Call",
            bg="red",
            fg="white",
            font=("Arial", 16),
            command=call_window.destroy
        ).pack(pady=30)

    def schedule_incoming_call(self):

        delay = random.randint(20000, 60000)

        self.root.after(
            delay,
            self.incoming_call
        )

    def incoming_call(self):

        #self.root.bell()
        
        caller = random.choice(
            list(self.contacts.keys())
        )

        number = self.contacts[caller]

        call_window = tk.Toplevel(self.root)
        call_window.title("Incoming Call")
        call_window.geometry("300x450")
        call_window.configure(bg="black")

        def ring():
            if call_window.winfo_exists():
                self.root.bell()
                call_window.after(1000, ring)
        
        ring()

        tk.Label(
            call_window,
            text="Incoming Call",
            bg="black",
            fg="white",
            font=("Arial", 20)
        ).pack(pady=20)

        tk.Label(
            call_window,
            text=caller,
            bg="black",
            fg="white",
            font=("Arial", 28)
        ).pack(pady=10)

        tk.Label(
            call_window,
            text=number,
            bg="black",
            fg="white",
            font=("Arial", 14)
        ).pack()

        def answer():

            answer_window = tk.Toplevel(self.root)
            answer_window.title("Call Active")
            answer_window.geometry("300x450")

            tk.Label(
                answer_window,
                text=f"In Call With\n{caller}",
                font=("Arial", 20)
            ).pack(pady=25)

            timer = tk.Label(
                answer_window,
                text="00:00",
                font=("Arial", 30)
            )

            timer.pack()

            seconds = [0]

            def update_timer():

                mins = seconds[0] // 60
                secs = seconds[0] % 60

                timer.config(
                    text=f"{mins:02}:{secs:02}"
                )

                seconds[0] += 1

                if answer_window.winfo_exists():
                    answer_window.after(
                        1000,
                        update_timer
                    )

            update_timer()

            tk.Button(
                answer_window,
                text="End Call",
                bg="red",
                fg="white",
                command=answer_window.destroy
            ).pack(pady=30)

            call_window.destroy()

        def decline():
            call_window.destroy()

        tk.Button(
            call_window,
            text="Answer",
            bg="green",
            fg="white",
            font=("Arial", 16),
            command=answer
        ).pack(
            side="left",
            expand=True,
            padx=20,
            pady=50
        )

        tk.Button(
            call_window,
            text="Decline",
            bg="red",
            fg="white",
            font=("Arial", 16),
            command=decline
        ).pack(
            side="right",
            expand=True,
            padx=20,
            pady=50
        )

        self.schedule_incoming_call()

    def open_messages(self):
        self.clear_screen()

        tk.Label(
            self.root,
            text="Messages",
            font=("Arial", 24)
        ).pack(pady=10)

        for contact in self.messages:

            tk.Button(
                self.root,
                text=contact,
                height=2,
                command=lambda c=contact:
                    self.open_conversation(c)
            ).pack(fill="x", padx=10, pady=2)

        self.add_home_button()

    def open_conversation(self, contact):

        self.clear_screen()

        tk.Label(
            self.root,
            text=contact,
            font=("Arial", 20)
        ).pack(pady=10)

        chat_container = tk.Frame(self.root)
        chat_container.pack(fill="both", expand=True)

        canvas = tk.Canvas(chat_container)
        scrollbar = tk.Scrollbar(
            chat_container,
            orient="vertical",
            command=canvas.yview
        )

        messages_frame = tk.Frame(canvas)

        for message in self.messages[contact]:

            outer = tk.Frame(messages_frame)
            outer.pack(fill="x", pady=2)

            if message["sender"] == "You":

                bubble = tk.Label(
                    outer,
                    text=f'{message["text"]}\n{message["time"]}',
                    bg="#007AFF",
                    fg="white",
                    padx=12,
                    pady=8,
                    justify="left",
                    wraplength=220
                )

                bubble.pack(
                    side="right",
                    padx=10
                )

            else:

                bubble = tk.Label(
                    outer,
                    text=f'{message["text"]}\n{message["time"]}',
                    bg="#E5E5EA",
                    fg="black",
                    padx=12,
                    pady=8,
                    justify="left",
                    wraplength=220
                )

                bubble.pack(
                    side="left",
                    padx=10
                )
        # AUTO SCROLL TO BOTTOM
        self.root.after(
            10,
            lambda: canvas.yview_moveto(1.0)
        )


        messages_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.create_window(
            (0, 0),
            window=messages_frame,
            anchor="nw"
        )

        canvas.configure(
            yscrollcommand=scrollbar.set
        )

        canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        #chat_box.config(state="disabled")

        message_var = tk.StringVar()

        entry = tk.Entry(
            self.root,
            textvariable=message_var
        )

        entry.pack(fill="x", padx=10, pady=5)

        def send_message():

            text = message_var.get().strip()

            if not text:
                return

            timestamp = datetime.now().strftime("%I:%M %p")

            self.messages[contact].append({
                "sender": "You",
                "text": text,
                "time": timestamp
            })


            replies = [
                "Okay!",
                "Sounds good.",
                "I'll call you later.",
                "Thanks!",
                "Got it.",
                "See you soon.",
                "That's interesting.",
                "I agree.",
                "No problem.",
                "Sure thing.",
                "Absolutely!",
                "I understand.",
                "Let's do it.",
                "I'll think about it.",
                "Can you explain more?",
                "What do you mean?",
                "I don't know.",
                "That's funny!",
                "I can't believe it!",
            ]

            import random

            reply_timestamp = datetime.now().strftime("%I:%M %p")

            self.messages[contact].append({
                "sender": contact,
                "text": random.choice(replies),
                "time": datetime.now().strftime("%I:%M %p")
            })

            self.open_conversation(contact)

        tk.Button(
            self.root,
            text="Send",
            height=2,
            bg="gray",
            fg="white",
            command=send_message
        ).pack(fill="x", padx=10)

        tk.Button(
            self.root,
            text="Back",
            bg="gray",
            fg="white",
            command=self.open_messages
        ).pack(fill="x")

    def add_home_button(self):

        tk.Button(
            self.root,
            text="⌂ Home",
            height=2,
            bg="gray",
            fg="white",
            command=self.show_home_screen
        ).pack(
            side="bottom",
            fill="x"
        )

    def load_settings(self):

        if os.path.exists("settings.json"):

            with open("settings.json", "r") as f:
                settings = json.load(f)

            self.pin = settings.get("pin", "1234")

        else:
            self.pin = "1234"


    def save_settings(self):

        settings = {
            "pin": self.pin
        }

        with open("settings.json", "w") as f:
            json.dump(settings, f, indent=4)

    def shutdown_phone(self):

        self.clear_screen()

        self.root.configure(bg="black")

        tk.Label(
            self.root,
            text="Phone Powered Off",
            bg="black",
            fg="white",
            font=("Arial", 24)
        ).pack(expand=True)

        tk.Button(
            self.root,
            text="⏻ Power On",
            height=3,
            command=self.boot_phone
        ).pack(fill="x", padx=20, pady=10)

        tk.Button(
            self.root,
            text="✖ Exit Program",
            bg="red",
            fg="white",
            height=3,
            command=self.root.destroy
        ).pack(fill="x", padx=20, pady=10)

    def boot_phone(self):

        self.clear_screen()

        tk.Label(
            self.root,
            text="Booting...",
            font=("Arial", 24),
            bg="black",
            fg="white"
        ).pack(expand=True)

        self.root.after(
            2000,
            self.finish_boot
        )

    def finish_boot(self):

        self.root.configure(
            bg=self.default_bg
        )

        self.show_lock_screen()

    



root = tk.Tk()
PhoneSimulator(root)
root.mainloop()