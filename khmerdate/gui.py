import tkinter as tk
from tkinter import messagebox
from khmerdate import gregorian_to_khmer_lunar, today

def khmer_date_formatter(date_dict, day, month, year):
    import datetime
    from khmerdate import khmer_day_of_week

    day_name = datetime.date(year, month, day).strftime("%A")
    day_name = khmer_day_of_week[day_name]

    return f"ថ្ងៃ{day_name} {date_dict['lunar_day']} ខែ{date_dict['lunar_month']} ឆ្នាំ{date_dict['zodiac_year']} {date_dict['stem']} ព.ស. {date_dict['lunar_year']}"

class KhmerDateConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Khmer Date Converter")

        # Create and place the widgets
        self.create_widgets()

    def create_widgets(self):
        # Frame for inputs
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10)

        # Day input
        tk.Label(input_frame, text="Day:").grid(row=0, column=0, padx=5, pady=5)
        self.day_entry = tk.Entry(input_frame, width=5)
        self.day_entry.grid(row=0, column=1, padx=5, pady=5)

        # Month input
        tk.Label(input_frame, text="Month:").grid(row=0, column=2, padx=5, pady=5)
        self.month_entry = tk.Entry(input_frame, width=5)
        self.month_entry.grid(row=0, column=3, padx=5, pady=5)

        # Year input
        tk.Label(input_frame, text="Year:").grid(row=0, column=4, padx=5, pady=5)
        self.year_entry = tk.Entry(input_frame, width=10)
        self.year_entry.grid(row=0, column=5, padx=5, pady=5)

        # Frame for buttons
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=5)

        # Convert button
        self.convert_button = tk.Button(button_frame, text="Convert", command=self.convert_date)
        self.convert_button.grid(row=0, column=0, padx=10)

        # Today button
        self.today_button = tk.Button(button_frame, text="Today", command=self.show_today)
        self.today_button.grid(row=0, column=1, padx=10)

        # Frame for result
        result_frame = tk.Frame(self.root)
        result_frame.pack(pady=10)

        # Result label
        self.result_label = tk.Label(result_frame, text="", font=("Khmer OS System", 14))
        self.result_label.pack()

    def convert_date(self):
        try:
            day = int(self.day_entry.get())
            month = int(self.month_entry.get())
            year = int(self.year_entry.get())

            khmer_date = gregorian_to_khmer_lunar(day, month, year)
            formatted_date = khmer_date_formatter(khmer_date, day, month, year)
            self.result_label.config(text=formatted_date)

        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numbers for day, month, and year.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def show_today(self):
        todays_date = today()
        self.result_label.config(text=todays_date)


def main():
    root = tk.Tk()
    app = KhmerDateConverterApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()