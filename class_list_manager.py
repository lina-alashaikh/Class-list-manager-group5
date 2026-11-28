# Class List Manager - Group 5
# MIS 211 Bonus Assignment (GitHub Teamwork)

names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]

# ===== Each student adds her function BELOW this line =====
# Written by: Lina Alashaikh (task 1)
def count_names(names):
    return len(names)
# Written by: Tasnim Alnasser (task 3)
def sort_names(names):
    return sorted(names)
    # Written by: Jawaher Alosaimi (task 6)
def to_upper(names):
    upper_names = []
    for name in names:
        upper_names.append(name.upper())
    return upper_names
    # Written by: Rama Al Haif (task 2)
def search_name(names, name):
    return name in names
    
# ===== Each student adds her function ABOVE this line =====

def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    print("Number of names:", count_names(names))
    print("Sorted names:", sort_names(names))
    print("Uppercase names:", to_upper(names))
    print("Is Sara in the list?", search_name(names, "Sara"))
    
main()
