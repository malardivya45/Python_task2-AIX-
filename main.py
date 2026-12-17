DIARY_FILE = "diary.txt"
SETTINGS_FILE = "settings.txt"
DEFAULT_PASSWORD = "diary123"
DEFAULT_SHIFT = 3
MAX_ATTEMPTS = 3
MOODS = ["Happy", "Okay", "Sad", "Stressed", "Excited"]
# 1. DATE HELPER CLASS
class DateHelper:
    def valid_date(self, date_text):
        try:
            parts = date_text.split("-")
            if len(parts) != 3:
                return False
            d = int(parts[0])
            m = int(parts[1])
            y = int(parts[2])
            if y < 1900 or y > 2100:
                return False
            if m < 1 or m > 12:
                return False
            leap = y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)
            month_days = [ 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31 ]
            if leap:
                month_days[1] = 29
            if d < 1 or d > month_days[m - 1]:
                return False
            return True
        except ValueError:
            return False
    def date_num(self, date_text):
        parts = date_text.split("-")
        d = parts[0]
        m = parts[1]
        y = parts[2]
        return int(y + m.zfill(2) + d.zfill(2))
    def get_date(self, prompt, default=""):
        while True:
            value = input(prompt).strip()
            if value == "" and default != "":
                return default
            if self.valid_date(value):
                return value
            print("Invalid date. Use DD-MM-YYYY.")
# 2. SECURITY CLASS
class Security:
    def shift(self, text, shift):
        result = ""
        lower = "abcdefghijklmnopqrstuvwxyz"
        upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        for ch in text:
            if ch in lower:
                position = lower.index(ch)
                result += lower[(position + shift) % 26]
            elif ch in upper:
                position = upper.index(ch)
                result += upper[(position + shift) % 26]
            else:
                result += ch
        return result
    def encode(self, text, shift):
        return self.shift(text, shift)
    def decode(self, text, shift):
        return self.shift(text, -shift)
    def login(self, password):
        attempt = 0
        while attempt < MAX_ATTEMPTS:
            entered = input("Enter password: ")
            if entered == password:
                return True
            attempt += 1
            print("Wrong password.")
            print("Attempts left:", MAX_ATTEMPTS - attempt)
        return False
# 3. DIARY ENTRY CLASS
class DiaryEntry:
    def __init__(self, date, title, mood, text):
        self.date = date
        self.title = title
        self.mood = mood
        self.text = text
# 4. FILE MANAGER CLASS
class FileManager:
    def __init__(self):
        self.security = Security()
        self.date_helper = DateHelper()
    def get_settings(self):
        try:
            file = open(SETTINGS_FILE, "r")
            line = file.readline().strip()
            file.close()
            parts = line.split("|")
            if len(parts) == 2:
                shift = int(parts[0])
                if 1 <= shift <= 25:
                    password = self.security.decode(parts[1], shift)
                    return password, shift
        except (FileNotFoundError, ValueError):
            pass
        return DEFAULT_PASSWORD, DEFAULT_SHIFT
    def put_settings(self, password, shift):
        encoded_password = self.security.encode(password, shift)
        file = open(SETTINGS_FILE, "w")
        file.write(str(shift) + "|" + encoded_password)
        file.close()
    def get_entries(self, shift):
        entries = []
        skipped = 0
        try:
            file = open(DIARY_FILE, "r")
        except FileNotFoundError:
            return entries, skipped
        for line in file:
            line = line.strip()
            if line == "":
                continue
            parts = line.split("|")
            if len(parts) != 4:
                skipped += 1
                continue
            date = parts[0]
            title = parts[1]
            mood = parts[2]
            saved_text = parts[3]
            if not self.date_helper.valid_date(date):
                skipped += 1
                continue
            if mood not in MOODS:
                skipped += 1
                continue
            text = self.security.decode(saved_text, shift)
            text = text.replace("~", "\n")
            entry = DiaryEntry(date, title, mood, text)
            entries.append(entry)
        file.close()
        return entries, skipped
    def put_entries(self, entries, shift):
        file = open(DIARY_FILE, "w")
        for entry in entries:
            text = entry.text.replace("\n", "~")
            text = self.security.encode(text, shift)
            line = (entry.date + "|" + entry.title + "|" + entry.mood + "|" + text + "\n")
            file.write(line)
        file.close()
# 5. MAIN DIARY CLASS
class Diary:
    def __init__(self):
        self.entries = []
        self.password = DEFAULT_PASSWORD
        self.shift = DEFAULT_SHIFT
        self.security = Security()
        self.date_helper = DateHelper()
        self.file_manager = FileManager()
        self.today = ""
    # INPUT HELPERS
    def get_num(self, prompt, low, high):
        while True:
            try:
                number = int(input(prompt))
                if low <= number <= high:
                    return number
                print("Enter a number between", low, "and", high)
            except ValueError:
                print("Enter a whole number.")
    def get_text(self, prompt, allow_empty=False):
        while True:
            value = input(prompt).strip()
            if value == "" and not allow_empty:
                print("This cannot be empty.")
                continue
            if "|" in value or "~" in value:
                print("Characters | and ~ are not allowed.")
                continue
            return value
    def yes_no(self, prompt):
        while True:
            answer = input(prompt).lower().strip()
            if answer == "y" or answer == "yes":
                return True
            if answer == "n" or answer == "no":
                return False
            print("Please type y or n.")
    def get_mood(self):
        number = 1
        for mood in MOODS:
            print(number, ".", mood)
            number += 1
        choice = self.get_num("Choose mood: ", 1, 5)
        return MOODS[choice - 1]
    def get_entry(self):
        while True:
            print("Write your entry. Type END to finish.")
            lines = []
            while True:
                line = input()
                if line.strip() == "END":
                    break
                if "|" in line or "~" in line:
                    print("Characters | and ~ are not allowed.")
                    continue
                lines.append(line)
            if len(lines) > 0:
                return "\n".join(lines)
            print("Entry cannot be empty.")
    # DISPLAY
    def show_entry(self, number, entry, show_text=True):
        print(number, ".", entry.date, "[" + entry.mood + "]", entry.title)
        if show_text:
            for line in entry.text.split("\n"):
                print("   ", line)
    def show_all(self, entries):
        if len(entries) == 0:
            print("No entries found.")
            return
        print("Showing", len(entries), "entries:")
        number = 1
        for entry in entries:
            self.show_entry(number, entry)
            number += 1
    # SORT ENTRIES
    def sort_dates(self):
        for i in range(len(self.entries)):
            for j in range(i + 1, len(self.entries)):
                date1 = self.date_helper.date_num(self.entries[i].date)
                date2 = self.date_helper.date_num(self.entries[j].date)
                if date1 > date2:
                    temp = self.entries[i]
                    self.entries[i] = self.entries[j]
                    self.entries[j] = temp
    # ADD ENTRY
    def add(self):
        date = self.date_helper.get_date("Date (Enter for today): ", self.today)
        title = self.get_text("Title: ")
        mood = self.get_mood()
        text = self.get_entry()
        entry = DiaryEntry(date, title, mood, text)
        self.entries.append(entry)
        self.sort_dates()
        self.save()
        print("Entry saved.")
    # VIEW ENTRIES
    def view(self):
        print("1. One date")
        print("2. Between two dates")
        print("3. All entries")
        choice = self.get_num("Choose: ", 1, 3)
        found = []
        if choice == 1:
            date = self.date_helper.get_date("Date: ")
            for entry in self.entries:
                if entry.date == date:
                    found.append(entry)
        elif choice == 2:
            start = self.date_helper.get_date("From date: ")
            end = self.date_helper.get_date("To date: ")
            if (self.date_helper.date_num(start) > self.date_helper.date_num(end)):
                print("Start date is after end date.")
                return
            for entry in self.entries:
                entry_date = self.date_helper.date_num(entry.date)
                if (self.date_helper.date_num(start) <= entry_date <= self.date_helper.date_num(end)):
                    found.append(entry)
        else:
            found = self.entries
        self.show_all(found)
    # SEARCH ENTRIES
    def search(self):
        keyword = self.get_text("Search keyword: ").lower()
        found = []
        for entry in self.entries:
            if (keyword in entry.title.lower() or keyword in entry.text.lower()):
                found.append(entry)
        if len(found) == 0:
            print("No entries found.")
            return
        print("Found", len(found), "entries:")
        for entry in found:
            print(entry.date, "[" + entry.mood + "]", entry.title)
            for line in entry.text.split("\n"):
                if keyword in line.lower():
                    print("   ", line)
                    break
    # DELETE ENTRY
    def delete(self):
        if len(self.entries) == 0:
            print("Diary is empty.")
            return
        number = 1
        for entry in self.entries:
            self.show_entry(number, entry, False)
            number += 1
        choice = self.get_num("Entry number to delete (0 to cancel): ", 0, len(self.entries))
        if choice == 0:
            return
        index = choice - 1
        self.show_entry(choice, self.entries[index])
        if self.yes_no("Delete this entry? (y/n): "):
            self.entries.pop(index)
            self.save()
            print("Entry deleted.")
        else:
            print("Delete cancelled.")
    # MOOD SUMMARY
    def moods(self):
        counts = {}
        for mood in MOODS:
            counts[mood] = 0
        for entry in self.entries:
            counts[entry.mood] += 1
        print("Mood summary:")
        for mood in MOODS:
            print(mood, counts[mood])
    # CHANGE PASSWORD
    def change_pass(self):
        current = input("Current password: ")
        if current != self.password:
            print("Wrong password.")
            return
        new_password = self.get_text("New password: ")
        confirm = input("Confirm password: ")
        if new_password != confirm:
            print("Passwords do not match.")
            return
        new_shift = self.get_num("New shift (1-25): ", 1, 25)
        self.password = new_password
        self.shift = new_shift
        self.file_manager.put_entries(self.entries, self.shift)
        self.file_manager.put_settings(self.password, self.shift)
        print("Password changed and entries re-encoded.")
    # SAVE
    def save(self):
        self.file_manager.put_entries(self.entries, self.shift)
        self.file_manager.put_settings(self.password, self.shift)
    # MENU
    def menu(self):
        print("\n===== PERSONAL DIARY =====")
        print("1. Write a new entry")
        print("2. View entries")
        print("3. Search by keyword")
        print("4. Delete an entry")
        print("5. Mood summary")
        print("6. Change password")
        print("7. Exit")
    # START
    def start(self):
        self.password, self.shift = (self.file_manager.get_settings())
        print("Welcome to your Personal Diary")
        if not self.security.login(self.password):
            print("Too many wrong attempts.")
            return
        self.entries, skipped = (self.file_manager.get_entries(self.shift))
        if skipped > 0:
            print("Damaged entries skipped:", skipped)
        self.today = self.date_helper.get_date("Enter today's date (DD-MM-YYYY): ")
        while True:
            self.menu()
            choice = self.get_num("Choose: ", 1, 7)
            if choice == 1:
                self.add()
            elif choice == 2:
                self.view()
            elif choice == 3:
                self.search()
            elif choice == 4:
                self.delete()
            elif choice == 5:
                self.moods()
            elif choice == 6:
                self.change_pass()
            else:
                print("Goodbye!")
                break
my_diary = Diary()
my_diary.start()