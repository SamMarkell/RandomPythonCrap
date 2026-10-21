import tkinter as tk
from tkinter import messagebox
import random
import json
import os

class LifeSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Life Simulator")
        self.root.geometry("700x500")

        # Family
        self.children = []

        # Stats
        self.age = 18
        self.money = 5000
        self.health = 100
        self.happiness = 70

        # Career
        self.jobs = [
            ("Unemployed", 0),
            ("Retail Worker", 25000),
            ("Office Assistant", 40000),
            ("Programmer", 70000),
            ("Senior Programmer", 100000),
            ("Software Engineer", 130000)
        ]

        self.job_level = 0

        # Relationship
        self.relationship = "Single"

        self.spouse = {
            "name": "",
            "age": 0,
            "love": 0,
            "happiness": 70
        }

        # Housing
        self.houses = [
            ("Parents' House", 0),
            ("Apartment", 20000),
            ("Small House", 100000),
            ("Large House", 300000),
            ("Mansion", 1000000)
        ]

        self.house_level = 0

        self.create_ui()
        self.update_display()

    def create_ui(self):
        self.stats_label = tk.Label(
            self.root,
            font=("Arial", 12),
            justify="left"
        )
        self.stats_label.pack(pady=10)

        self.log = tk.Text(self.root, height=12, width=75)
        self.log.pack()

        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Button(
            frame,
            text="Work",
            width=15,
            command=self.work
        ).grid(row=0, column=0)

        tk.Button(
            frame,
            text="Study",
            width=15,
            command=self.study
        ).grid(row=0, column=1)

        tk.Button(
            frame,
            text="Date",
            width=15,
            command=self.date
        ).grid(row=0, column=2)

        tk.Button(
            frame,
            text="Buy House",
            width=15,
            command=self.buy_house
        ).grid(row=1, column=0)

        tk.Button(
            frame,
            text="Exercise",
            width=15,
            command=self.exercise
        ).grid(row=1, column=1)

        tk.Button(
            frame,
            text="Next Year",
            width=15,
            command=self.next_year
        ).grid(row=1, column=2)

        tk.Button(
            frame,
            text="Have Child",
            width=15,
            command=self.have_child
        ).grid(row=2,column=0)

        tk.Button(
            frame,
            text="Save Game",
            width=15,
            command=self.save_game
        ).grid(row=2,column=1)

        tk.Button(
            frame,
            text="Load Game",
            width=15,
            command=self.load_game
        ).grid(row=2,column=2)

        tk.Button(
            frame,
            text="Family",
            width=15,
            command=self.show_family
        ).grid(row=3,column=0)

        tk.Button(
            frame,
            text="Spend Time",
            width=15,
            command=self.spend_time
        ).grid(row=2,column=3)

        tk.Button(
            frame,
            text="Family Outing",
            width=15,
            command=self.family_outing
        ).grid(row=3,column=1)

        tk.Button(
            frame,
            text="View Spouse",
            width=15,
            command=self.view_spouse
        ).grid(row=3,column=2)

        tk.Button(
            frame,
            text="Spend Time With Kids",
            width=15,
            command=self.play_with_kids
        ).grid(row=3,column=3)


    def update_display(self):
        job_name = self.jobs[self.job_level][0]
        house_name = self.houses[self.house_level][0]

        children_text = f"{len(self.children)}"

        self.stats_label.config(
            text=
            f"Age: {self.age}\n"
            f"Money: ${self.money:,.0f}\n"
            f"Health: {self.health}\n"
            f"Happiness: {self.happiness}\n"
            f"Job: {job_name}\n"
            f"Relationship: {self.relationship}\n"
            f"Children: {children_text}\n"
            f"Home: {house_name}"
        )

    def log_message(self, text):
        self.log.insert(tk.END, text + "\n")
        self.log.see(tk.END)

    def work(self):
        salary = self.jobs[self.job_level][1]

        earned = salary // 12

        self.money += earned
        self.happiness -= 5

        self.log_message(
            f"You worked and earned ${earned:,}"
        )

        self.update_display()

    def study(self):
        self.money -= 1000
        self.happiness -= 2

        if random.random() < 0.35 and self.job_level < len(self.jobs)-1:
            self.job_level += 1
            self.log_message(
                f"Promotion! New job: {self.jobs[self.job_level][0]}"
            )
        else:
            self.log_message("You improved your skills.")

        self.update_display()

    def date(self):
        if self.relationship == "Single":

            if random.random() < 0.5:
                self.relationship = "Dating"
                self.happiness += 15
                self.log_message("You started dating someone!")
            else:
                self.log_message("The date didn't work out.")

        elif self.relationship == "Dating":

            if random.random() < 0.3:

                names = [
                    "Alex", "Taylor", "Jordan",
                    "Morgan", "Sam", "Casey",
                    "Emma", "Sophia", "Liam"
                ]

                self.relationship = "Married"

                self.spouse = {
                    "name": random.choice(names),
                    "age": self.age,
                    "love": 80,
                    "happiness": 70
                }

                self.happiness += 25

                self.log_message(
                    f"You married {self.spouse['name']}!"
                )


        self.update_display()

    def buy_house(self):

        if self.house_level >= len(self.houses)-1:
            self.log_message("You already own the best house.")
            return

        next_house = self.houses[self.house_level + 1]

        if self.money >= next_house[1]:
            self.money -= next_house[1]
            self.house_level += 1

            self.happiness += 10

            self.log_message(
                f"Purchased {next_house[0]}!"
            )
        else:
            self.log_message(
                f"Need ${next_house[1]:,}"
            )

        self.update_display()

    def exercise(self):
        self.health += 10
        self.happiness += 5

        if self.health > 100:
            self.health = 100

        self.log_message(
            "You exercised and feel healthier."
        )

        self.update_display()

    def next_year(self):

        self.age += 1

        self.health -= random.randint(1, 5)
        self.happiness -= random.randint(0, 3)

        # Random events
        event = random.randint(1, 5)

        if event == 1:
            bonus = random.randint(1000, 15000)
            self.money += bonus
            self.log_message(
                f"Lucky investment! +${bonus:,}"
            )

        elif event == 2:
            cost = random.randint(500, 5000)
            self.money -= cost
            self.log_message(
                f"Unexpected expense! -${cost:,}"
            )

        elif event == 3:
            self.health -= 10
            self.log_message(
                "You got sick this year."
            )

        elif event == 4:
            self.happiness += 10
            self.log_message(
                "Amazing vacation!"
            )

        if self.health <= 0:
            messagebox.showinfo(
                "Game Over",
                f"You lived to age {self.age}"
            )
            self.root.destroy()
            return

        self.update_display()

        for child in self.children:
            child["age"] += 1

        for child in self.children:
            if child["age"] == 5:
                self.log_message(
                    f"{child['name']} started school."
                )

            elif child["age"] == 18:
                self.log_message(
                    f"{child['name']} became an adult."
                )

        child_cost = len(self.children) * 2000

        if child_cost > 0:
            self.money -= child_cost

            self.log_message(
                f"Family expenses cost ${child_cost:,} this year."
            )

        if self.relationship == "Married":

            self.spouse["age"] += 1

            event = random.randint(1, 8)

            if event == 1:
                self.spouse["love"] += 5

                self.log_message(
                    f"{self.spouse['name']} surprised "
                    "you with a thoughtful gift."
                )

            elif event == 2:

                self.spouse["love"] -= 10

                self.log_message(
                    f"You argued with "
                    f"{self.spouse['name']}."
                )

            elif event == 3:

                self.spouse["love"] += 3

                self.log_message(
                    "You had a wonderful anniversary."
                )

        if self.relationship == "Married":

            if self.spouse["love"] <= 0:

                self.relationship = "Single"

                self.log_message(
                    f"{self.spouse['name']} divorced you."
                )

                self.spouse = {
                    "name": "",
                    "age": 0,
                    "love": 0,
                    "happiness": 0
                }

    def have_child(self):

        if self.relationship != "Married":
            self.log_message("You must be married first.")
            return

        name_pool = [
            "Emma","Liam","Noah","Olivia",
            "Sophia","Jackson","Ava","Lucas"
        ]

        child = {
            "name": random.choice(name_pool),
            "age": 0,
            "happiness": 70,
            "personality": random.choice([
                "Athletic",
                "Creative",
                "Smart",
                "Funny",
                "Shy",
                "Ambitious"
            ])
        }

        self.children.append(child)

        self.happiness += 20

        self.log_message(
            f"You welcomed a child named {child['name']}!"
        )

        self.update_display()

    def save_game(self):

        save_data = {

            "age": self.age,
            "money": self.money,
            "health": self.health,
            "happiness": self.happiness,

            "job_level": self.job_level,
            "house_level": self.house_level,

            "relationship": self.relationship,
            "spouse": self.spouse,
            "children": self.children
        }

        with open("savegame.json", "w") as f:
            json.dump(save_data, f)

        self.log_message("Game Saved.")

    def load_game(self):

        if not os.path.exists("savegame.json"):
            self.log_message("No save found.")
            return

        with open("savegame.json","r") as f:
            data = json.load(f)

        self.age = data["age"]
        self.money = data["money"]
        self.health = data["health"]
        self.happiness = data["happiness"]

        self.job_level = data["job_level"]
        self.house_level = data["house_level"]

        self.relationship = data["relationship"]
        self.spouse = data["spouse"]
        self.children = data["children"]

        self.log_message("Game Loaded.")

        self.update_display()

    def show_family(self):

        if not self.children:
            messagebox.showinfo(
                "Family",
                "You have no children."
            )
            return

        text = ""

        for child in self.children:
            text += (
                f"{child['name']} "
                f"(Age {child['age']})\n"
            )

        messagebox.showinfo(
            "Your Family",
            text
        )

    def spend_time(self):

        if self.relationship != "Married":
            self.log_message(
                "You are not married."
            )
            return

        self.spouse["love"] += 5
        self.happiness += 5

        self.log_message(
            f"You spent quality time with "
            f"{self.spouse['name']}."
        )

        self.update_display()

    def family_outing(self):

        cost = 500

        if self.money < cost:
            self.log_message(
                "Not enough money."
            )
            return

        self.money -= cost

        self.happiness += 10

        if self.relationship == "Married":
            self.spouse["love"] += 3

        self.log_message(
            "Your family enjoyed a fun outing."
        )

        self.update_display()

    def view_spouse(self):

        if self.relationship != "Married":
            messagebox.showinfo(
                "Spouse",
                "You are not married."
            )
            return

        info = (
            f"Name: {self.spouse['name']}\n"
            f"Age: {self.spouse['age']}\n"
            f"Love: {self.spouse['love']}\n"
            f"Happiness: {self.spouse['happiness']}"
        )

        messagebox.showinfo(
            "Spouse Information",
            info
        )

    def play_with_kids(self):

        if not self.children:
            self.log_message(
                "You have no children."
            )
            return

        self.happiness += 8

        for child in self.children:
            child["happiness"] = child.get(
                "happiness", 70
            ) + 5

        self.log_message(
            "You spent time with your children."
        )

        self.update_display()


root = tk.Tk()
game = LifeSimulator(root)
root.mainloop()