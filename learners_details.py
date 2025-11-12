# ===== Task 3: Learners’ Marks and Grade System =====
import matplotlib.pyplot as plt

class Learner:
    def __init__(self, number, name, class_name, gender):
        self.number = number
        self.name = name
        self.class_name = class_name
        self.gender = gender
        self.subjects = {
            "English": 0,
            "Science": 0,
            "Mathematics": 0,
            "Kiswahili": 0,
            "Social Studies": 0
        }

    def input_marks(self):
        print("\nEnter marks for the following subjects:")
        for subject in self.subjects:
            while True:
                try:
                    mark = float(input(f"{subject}: "))
                    if 0 <= mark <= 100:
                        self.subjects[subject] = mark
                        break
                    else:
                        print("Marks should be between 0 and 100.")
                except ValueError:
                    print("Please enter a valid number.")

    def compute_results(self):
        total = sum(self.subjects.values())
        average = total / len(self.subjects)
        grade = self.determine_grade(average)
        return total, round(average, 2), grade

    @staticmethod
    def determine_grade(average):
        if average >= 80:
            return "Exceeding expectations"
        elif average >= 60:
            return "Meeting expectations"
        elif average >= 40:
            return "Approaching expectations"
        else:
            return "Below expectations"

    def display_report(self):
        total, average, grade = self.compute_results()
        print("\n========== LEARNER REPORT ==========")
        print(f"Number : {self.number}")
        print(f"Name   : {self.name}")
        print(f"Class  : {self.class_name}")
        print(f"Gender : {self.gender}")
        print("-----------------------------------")
        for subject, mark in self.subjects.items():
            print(f"{subject:<15}: {mark}")
        print("-----------------------------------")
        print(f"Total Marks : {total}")
        print(f"Average     : {average:.2f}")
        print(f"Grade       : {grade}")
        print("===================================\n")
        return average

    def plot_graph(self):
        subjects = list(self.subjects.keys())
        marks = list(self.subjects.values())
        plt.bar(subjects, marks, color='skyblue')
        plt.xlabel("Subjects")
        plt.ylabel("Marks")
        plt.title(f"{self.name}'s Performance")
        plt.ylim(0, 100)
        plt.show()


# --- Main Program ---
print("===== Learner Marks and Grading System =====")
number = input("Enter Learner Number: ")
name = input("Enter Learner Name: ")
class_name = input("Enter Class: ")
gender = input("Enter Gender (M/F): ")

learner = Learner(number, name, class_name, gender)
learner.input_marks()
learner.display_report()
learner.plot_graph()
