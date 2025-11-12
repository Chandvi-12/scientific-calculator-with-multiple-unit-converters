import tkinter as tk
from tkinter import ttk, messagebox, Menu, filedialog, Toplevel
import math
import time
import os
import sys

class CalculatorApp:
    def __init__(self, master):
        self.master = master
        master.title("SciPy Advanced Calculator")
        master.geometry("800x700")

        # Dark, modern theme colors
        self.BG_DARK = "#1E1E1E"
        self.BG_LIGHT = "#2D2D2D"
        self.FG_TEXT = "#E0E0E0"
        self.COLOR_ACCENT = "#FF9900"
        self.COLOR_EQUAL = "#1ABC9C"
        self.COLOR_ERROR = "#C0392B"

        master.configure(bg=self.BG_DARK)
        master.resizable(True, False)

        # Variables
        self.current_expression = ""
        self.name_var = tk.StringVar()
        self.history = []

        # Conversion Variables (All initialized here)
        self.temp_input_var = tk.DoubleVar()
        self.temp_from_var = tk.StringVar(value='Celsius')
        self.temp_to_var = tk.StringVar(value='Fahrenheit')
        self.temp_result_var = tk.StringVar(value='Result: 0.0')

        self.length_input_var = tk.DoubleVar()
        self.length_from_var = tk.StringVar(value='Meters')
        self.length_to_var = tk.StringVar(value='Feet')
        self.length_result_var = tk.StringVar(value='Result: 0.0')

        self.volume_input_var = tk.DoubleVar()
        self.volume_from_var = tk.StringVar(value='Liters')
        self.volume_to_var = tk.StringVar(value='Gallons')
        self.volume_result_var = tk.StringVar(value='Result: 0.0')

        self.weight_input_var = tk.DoubleVar()
        self.weight_from_var = tk.StringVar(value='Kilograms')
        self.weight_to_var = tk.StringVar(value='Pounds')
        self.weight_result_var = tk.StringVar(value='Result: 0.0')

        self.area_input_var = tk.DoubleVar()
        self.area_from_var = tk.StringVar(value='Square Meters')
        self.area_to_var = tk.StringVar(value='Square Feet')
        self.area_result_var = tk.StringVar(value='Result: 0.0')

        self.speed_input_var = tk.DoubleVar()
        self.speed_from_var = tk.StringVar(value='Meters per Second')
        self.speed_to_var = tk.StringVar(value='Kilometers per Hour')
        self.speed_result_var = tk.StringVar(value='Result: 0.0')

        self.pressure_input_var = tk.DoubleVar()
        self.pressure_from_var = tk.StringVar(value='Pascal (Pa)')
        self.pressure_to_var = tk.StringVar(value='PSI')
        self.pressure_result_var = tk.StringVar(value='Result: 0.0')

        self.power_input_var = tk.DoubleVar()
        self.power_from_var = tk.StringVar(value='Watts')
        self.power_to_var = tk.StringVar(value='Horsepower')
        self.power_result_var = tk.StringVar(value='Result: 0.0')

        self.num_sys_input_var = tk.StringVar()
        self.num_sys_from_var = tk.StringVar(value='Decimal')
        self.num_sys_to_var = tk.StringVar(value='Binary')
        self.num_sys_result_var = tk.StringVar(value='Result: 0')


        # Style Configuration
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TButton', font=('Helvetica', 16), background=self.BG_LIGHT, foreground=self.FG_TEXT, borderwidth=0, focuscolor=self.BG_LIGHT, relief=tk.FLAT, padding=15)
        style.map('TButton', background=[('active', '#444444')], foreground=[('active', self.FG_TEXT)])
        style.configure('Eq.TButton', font=('Helvetica', 16, 'bold'), background=self.COLOR_EQUAL, foreground=self.BG_DARK, borderwidth=0)
        style.map('Eq.TButton', background=[('active', '#16A085')])
        style.configure('Welcome.TFrame', background=self.BG_DARK)
        style.configure('Welcome.TButton', font=('Helvetica', 18, 'bold'), background=self.COLOR_ACCENT, foreground=self.BG_DARK, borderwidth=0, padding=15)
        style.map('Welcome.TButton', background=[('active', '#FFC366')])
        style.configure("TNotebook", background=self.BG_DARK, borderwidth=0)
        style.configure("TNotebook.Tab", background=self.BG_LIGHT, foreground=self.FG_TEXT, padding=[10, 5])
        style.map("TNotebook.Tab", background=[("selected", self.BG_DARK)], foreground=[("selected", self.COLOR_ACCENT)])
        style.configure("Converter.TFrame", background=self.BG_DARK)

        # New Style for Unit Selection Button
        style.configure('UnitSelect.TButton', font=('Helvetica', 14), background=self.BG_LIGHT, foreground=self.FG_TEXT, borderwidth=1, relief=tk.FLAT, bordercolor=self.COLOR_ACCENT, padding=[10, 5])
        style.map('UnitSelect.TButton', background=[('active', '#444444')])

        # Initial Page Setup
        self.welcome_page()

    # --- UI & NAVIGATION ---
    def add_exit_button(self):
        """Adds a prominent Exit button to the top right of the main window."""
        exit_button = tk.Button(self.master, text="❌", command=self.master.quit,
                                font=('Helvetica', 12, 'bold'), fg=self.COLOR_ERROR, bg=self.BG_DARK, bd=0, relief=tk.FLAT, activebackground=self.BG_DARK, activeforeground=self.COLOR_ERROR)
        exit_button.place(relx=1.0, rely=0, x=-5, y=5, anchor='ne')

    def welcome_page(self):
        for widget in self.master.winfo_children():
            widget.destroy()

        self.welcome_frame = ttk.Frame(self.master, style='Welcome.TFrame', padding="40")
        self.welcome_frame.pack(expand=True, fill='both')

        tk.Label(self.welcome_frame, text="🚀 SciPy Calc Pro", font=('Helvetica', 36, 'bold'), fg=self.COLOR_ACCENT, bg=self.BG_DARK).pack(pady=(50, 20))
        tk.Label(self.welcome_frame, text="A high-performance scientific calculator.", font=('Helvetica', 18), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=(0, 30))
        tk.Label(self.welcome_frame, text="Enter Your Name:", font=('Helvetica', 14), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)

        self.name_entry = ttk.Entry(self.welcome_frame, textvariable=self.name_var, font=('Helvetica', 20), width=25, justify='center')
        self.name_entry.pack(pady=10, ipady=8)
        self.name_entry.focus_set()

        ttk.Button(self.welcome_frame, text="Begin Calculation", command=self.start_transition, style='Welcome.TButton').pack(pady=(40, 20), ipadx=20, ipady=10)
        self.add_exit_button() # Add exit button to welcome screen too

    def start_transition(self):
        user_name = self.name_var.get().strip()
        if not user_name:
            messagebox.showerror("Input Error", "Please enter your name.")
            return

        start_btn = self.welcome_frame.winfo_children()[-1]
        start_btn.configure(style='Eq.TButton')
        self.master.update()
        time.sleep(0.1)
        start_btn.configure(style='Welcome.TButton')
        self.master.update()

        self.show_main_interface(user_name)

    def show_main_interface(self, user_name):
        self.welcome_frame.destroy()

        self.notebook = ttk.Notebook(self.master)
        self.notebook.pack(expand=True, fill='both', padx=10, pady=10)

        self.calc_tab = ttk.Frame(self.notebook, style='Converter.TFrame')
        self.notebook.add(self.calc_tab, text="Scientific Calculator")
        self.setup_scientific_calculator(self.calc_tab, user_name)

        self.convert_tab = ttk.Frame(self.notebook, style='Converter.TFrame')
        self.notebook.add(self.convert_tab, text="Unit Conversions")
        self.setup_unit_converter(self.convert_tab)

        self.add_exit_button() # Re-add exit button to main interface

    # --- SCIENTIFIC CALCULATOR SETUP & LOGIC (ENHANCED) ---
    def setup_scientific_calculator(self, parent_frame, user_name):
        tk.Label(parent_frame, text=f"Welcome, {user_name.title()}", font=('Helvetica', 18),
                 fg=self.COLOR_ACCENT, bg=self.BG_DARK).grid(row=0, column=0, columnspan=6, pady=(0, 15))

        self.display = tk.Entry(parent_frame, font=('Helvetica', 32), bd=0, relief=tk.FLAT,
                                justify='right', bg='#3A3A3A', fg=self.FG_TEXT, insertbackground=self.COLOR_ACCENT)
        self.display.grid(row=1, column=0, columnspan=6, sticky='nsew', ipady=15, pady=(0, 20))
        self.display.insert(0, "0")

        # Configure 6 columns for the expanded button set
        for i in range(1, 8): parent_frame.grid_rowconfigure(i, weight=1)
        for i in range(6): parent_frame.grid_columnconfigure(i, weight=1)

        self._create_calc_buttons(parent_frame)

    def _create_calc_buttons(self, parent_frame):
        # Expanded Button Layout (6 columns wide)
        buttons = [
            ['sinh', 'cosh', 'tanh', 'log2', 'n!', 'mod'], # New Row for Hyperbolic/Advanced
            ['sin', 'cos', 'tan', '(', ')', 'AC'],
            ['log', 'sqrt', 'x^y', 'C', 'CE', '/'],
            ['7', '8', '9', '*', 'π', 'e'],
            ['4', '5', '6', '-', '(', ')'],
            ['1', '2', '3', '+', '=', '=']
        ]

        row_val = 2
        for row in buttons:
            col_val = 0
            for button_text in row:
                if button_text == '=' and row_val == 6 and col_val == 4:
                    btn = ttk.Button(parent_frame, text=button_text, command=self.calculate, style='Eq.TButton')
                    btn.grid(row=row_val, column=col_val, columnspan=2, sticky='nsew', padx=5, pady=5)
                    col_val += 2
                elif button_text == 'AC':
                     btn = ttk.Button(parent_frame, text=button_text, command=lambda t=button_text: self.button_click(t), style='TButton')
                     btn.grid(row=row_val, column=col_val, sticky='nsew', padx=5, pady=5)
                     col_val += 1
                elif button_text in ['π', 'e']:
                     btn = ttk.Button(parent_frame, text=button_text, command=lambda t=button_text: self.button_click(t), style='TButton')
                     btn.grid(row=row_val, column=col_val, sticky='nsew', padx=5, pady=5)
                     col_val += 1
                else:
                    btn = ttk.Button(parent_frame, text=button_text, command=lambda t=button_text: self.button_click(t))
                    btn.grid(row=row_val, column=col_val, sticky='nsew', padx=5, pady=5)
                    col_val += 1

                # Bind animations to all buttons
                btn.bind('<ButtonPress-1>', lambda event, b=btn: self.animate_button_press(b))
                btn.bind('<ButtonRelease-1>', lambda event, b=btn: self.animate_button_release(b))

            row_val += 1

        # Add 0, decimal, and +/- row
        ttk.Button(parent_frame, text='0', command=lambda: self.button_click('0')).grid(row=7, column=0, columnspan=2, sticky='nsew', padx=5, pady=5)
        ttk.Button(parent_frame, text='.', command=lambda: self.button_click('.')).grid(row=7, column=2, sticky='nsew', padx=5, pady=5)
        ttk.Button(parent_frame, text='±', command=lambda: self.button_click('±')).grid(row=7, column=3, sticky='nsew', padx=5, pady=5)
        # AC and CE are moved up, the last column is now operators

    def factorial(self, n):
        """Calculates factorial safely."""
        if n < 0 or not isinstance(n, int):
            raise ValueError("Factorial only defined for non-negative integers.")
        return math.factorial(n)

    def button_click(self, text):
        current = self.display.get()
        if current == "0" and text.isdigit():
            current = ""

        # Handle new advanced functions
        if text in ['sin', 'cos', 'tan', 'log', 'sqrt', 'sinh', 'cosh', 'tanh', 'log2']:
            self.current_expression = current + text + "("
        elif text == 'x^y':
            self.current_expression = current + ""
        elif text == 'n!':
            self.current_expression = current + "!"
        elif text == 'mod':
            self.current_expression = current + "%"
        elif text == 'C':
            self.current_expression = current[:-1]
        elif text == 'CE':
            self.current_expression = ""
        elif text == 'AC':
            self.current_expression = "0"
        elif text == 'π':
            self.current_expression = current + str(math.pi)
        elif text == 'e':
            self.current_expression = current + str(math.e)
        elif text == '±':
            if current and current[0] == '-':
                self.current_expression = current[1:]
            else:
                self.current_expression = '-' + current
        else:
            self.current_expression = current + text

        self.display.delete(0, tk.END)
        self.display.insert(0, self.current_expression)

    def calculate(self):
        try:
            expression_in = self.display.get()
            expression = expression_in

            # Enhanced Function Replacement:
            expression = expression.replace("sin(", "math.sin(math.radians(")
            expression = expression.replace("cos(", "math.cos(math.radians(")
            expression = expression.replace("tan(", "math.tan(math.radians(")
            expression = expression.replace("log(", "math.log10(")
            expression = expression.replace("log2(", "math.log2(")
            expression = expression.replace("sqrt(", "math.sqrt(")
            expression = expression.replace("sinh(", "math.sinh(")
            expression = expression.replace("cosh(", "math.cosh(")
            expression = expression.replace("tanh(", "math.tanh(")
            expression = expression.replace("mod", "%") # Modulus is standard Python operator

            # Factorial replacement (needs to be carefully handled)
            if '!' in expression:
                # Simple implementation assumes X! format
                import re
                def replace_factorial(match):
                    num = int(match.group(1))
                    return str(self.factorial(num))
                # Regex looks for a number or a closed parenthesis followed by !
                expression = re.sub(r'(\d+)!', replace_factorial, expression)
                expression = re.sub(r'\)(!)', lambda m: str(self.factorial(int(eval(m.group(1))))), expression) # Basic logic for (X)!

            if expression.count('(') > expression.count(')'):
                 expression += ')' * (expression.count('(') - expression.count(')'))

            result = str(eval(expression))

            self.history.append(f"{expression_in} = {result}")

            self.display.delete(0, tk.END)
            self.display.insert(0, result)
            self.current_expression = result

        except ZeroDivisionError:
            self.display.delete(0, tk.END)
            self.display.insert(0, "Div by Zero Error")
            self.current_expression = ""
        except Exception as e:
            self.display.delete(0, tk.END)
            self.display.insert(0, "Syntax Error")
            self.current_expression = ""
            print(f"Error during calculation: {e}") # Log error for debugging

    # -----------------------------------------------------------------
    # --- UNIT CONVERTER SETUP & LOGIC (ENHANCED UI) ---
    # -----------------------------------------------------------------
    def create_unit_select_button(self, frame, var, units):
        """Creates a styled button that opens a selection menu (like a custom combobox)."""

        def open_selection_menu(event):
            menu = Toplevel(frame, bg=self.BG_LIGHT, relief=tk.FLAT, bd=0)
            # Position the Toplevel below the button
            menu.wm_overrideredirect(True)
            menu.update_idletasks()

            btn_x = event.widget.winfo_rootx()
            btn_y = event.widget.winfo_rooty()
            btn_h = event.widget.winfo_height()

            menu.wm_geometry(f"+{btn_x}+{btn_y + btn_h}")

            for unit in units:
                button = tk.Button(menu, text=unit,
                                   font=('Helvetica', 12),
                                   fg=self.FG_TEXT, bg=self.BG_LIGHT,
                                   bd=0, relief=tk.FLAT,
                                   width=30, anchor='w',
                                   activebackground='#444444',
                                   activeforeground=self.COLOR_ACCENT,
                                   command=lambda u=unit: (var.set(u), menu.destroy()))
                button.pack(padx=2, pady=1, fill='x')

            # Give focus to the menu to allow it to close when clicking elsewhere
            menu.focus_set()
            menu.bind('<FocusOut>', lambda e: menu.destroy())

        # Create the styled selection button
        select_button = ttk.Button(frame, textvariable=var, style='UnitSelect.TButton')
        select_button.bind('<Button-1>', open_selection_menu)
        return select_button

    def setup_unit_converter(self, parent_frame):
        self.converter_notebook = ttk.Notebook(parent_frame)
        self.converter_notebook.pack(expand=True, fill='both', padx=10, pady=10)

        # 1. Length
        length_frame = ttk.Frame(self.converter_notebook, style='Converter.TFrame', padding=20)
        self.converter_notebook.add(length_frame, text="Length")
        self.create_length_converter(length_frame)

        # 2. Area
        area_frame = ttk.Frame(self.converter_notebook, style='Converter.TFrame', padding=20)
        self.converter_notebook.add(area_frame, text="Area")
        self.create_area_converter(area_frame)

        # 3. Volume
        volume_frame = ttk.Frame(self.converter_notebook, style='Converter.TFrame', padding=20)
        self.converter_notebook.add(volume_frame, text="Volume")
        self.create_volume_converter(volume_frame)

        # 4. Weight
        weight_frame = ttk.Frame(self.converter_notebook, style='Converter.TFrame', padding=20)
        self.converter_notebook.add(weight_frame, text="Weight")
        self.create_weight_converter(weight_frame)

        # 5. Temperature
        temp_frame = ttk.Frame(self.converter_notebook, style='Converter.TFrame', padding=20)
        self.converter_notebook.add(temp_frame, text="Temperature")
        self.create_temperature_converter(temp_frame)

        # 6. Speed
        speed_frame = ttk.Frame(self.converter_notebook, style='Converter.TFrame', padding=20)
        self.converter_notebook.add(speed_frame, text="Speed")
        self.create_speed_converter(speed_frame)

        # 7. Pressure
        pressure_frame = ttk.Frame(self.converter_notebook, style='Converter.TFrame', padding=20)
        self.converter_notebook.add(pressure_frame, text="Pressure")
        self.create_pressure_converter(pressure_frame)

        # 8. Power
        power_frame = ttk.Frame(self.converter_notebook, style='Converter.TFrame', padding=20)
        self.converter_notebook.add(power_frame, text="Power")
        self.create_power_converter(power_frame)

        # 9. Number System
        num_sys_frame = ttk.Frame(self.converter_notebook, style='Converter.TFrame', padding=20)
        self.converter_notebook.add(num_sys_frame, text="Number System")
        self.create_num_sys_converter(num_sys_frame)

    # --- ALL CONVERTER GUI FUNCTIONS using create_unit_select_button ---
    # This pattern is repeated for all converters now.

    def create_length_converter(self, frame):
        tk.Label(frame, text="Length Converter", font=('Helvetica', 24, 'bold'), fg=self.COLOR_ACCENT, bg=self.BG_DARK).pack(pady=(0, 20))
        tk.Label(frame, text="Value:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=5)
        ttk.Entry(frame, textvariable=self.length_input_var, font=('Helvetica', 16), justify='center').pack(pady=5, ipady=5)
        units = ['Meters', 'Kilometers', 'Centimeters', 'Feet', 'Miles', 'Inches']
        tk.Label(frame, text="From:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.length_from_var, units).pack(pady=5)
        tk.Label(frame, text="To:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.length_to_var, units).pack(pady=5)
        ttk.Button(frame, text="Convert", command=self.convert_length, style='Welcome.TButton').pack(pady=20, ipadx=10)
        tk.Label(frame, textvariable=self.length_result_var, font=('Helvetica', 18, 'bold'), fg=self.COLOR_EQUAL, bg=self.BG_DARK).pack(pady=10)

    def convert_length(self):
        try:
            value = self.length_input_var.get()
            from_unit = self.length_from_var.get()
            to_unit = self.length_to_var.get()
            factors = {'Meters': 1.0, 'Kilometers': 1000.0, 'Centimeters': 0.01, 'Feet': 0.3048, 'Miles': 1609.34, 'Inches': 0.0254}
            base_val = value * factors[from_unit]
            result = base_val / factors[to_unit]
            self.length_result_var.set(f"Result: {result:.6f} {to_unit}")
        except Exception:
            self.length_result_var.set("Error: Invalid input")
            messagebox.showerror("Conversion Error", "Please enter a valid number.")

    def create_area_converter(self, frame):
        tk.Label(frame, text="Area Converter", font=('Helvetica', 24, 'bold'), fg=self.COLOR_ACCENT, bg=self.BG_DARK).pack(pady=(0, 20))
        tk.Label(frame, text="Value:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=5)
        ttk.Entry(frame, textvariable=self.area_input_var, font=('Helvetica', 16), justify='center').pack(pady=5, ipady=5)
        units = ['Square Meters', 'Square Kilometers', 'Square Feet', 'Acres', 'Hectares']
        tk.Label(frame, text="From:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.area_from_var, units).pack(pady=5)
        tk.Label(frame, text="To:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.area_to_var, units).pack(pady=5)
        ttk.Button(frame, text="Convert", command=self.convert_area, style='Welcome.TButton').pack(pady=20, ipadx=10)
        tk.Label(frame, textvariable=self.area_result_var, font=('Helvetica', 18, 'bold'), fg=self.COLOR_EQUAL, bg=self.BG_DARK).pack(pady=10)

    def convert_area(self):
        try:
            value = self.area_input_var.get()
            from_unit = self.area_from_var.get()
            to_unit = self.area_to_var.get()
            factors = {'Square Meters': 1.0, 'Square Kilometers': 1000000.0, 'Square Feet': 0.092903, 'Acres': 4046.86, 'Hectares': 10000.0}
            base_val = value * factors[from_unit]
            result = base_val / factors[to_unit]
            self.area_result_var.set(f"Result: {result:.6f} {to_unit}")
        except Exception:
            self.area_result_var.set("Error: Invalid input")
            messagebox.showerror("Conversion Error", "Please enter a valid number for Area.")

    def create_volume_converter(self, frame):
        tk.Label(frame, text="Volume Converter", font=('Helvetica', 24, 'bold'), fg=self.COLOR_ACCENT, bg=self.BG_DARK).pack(pady=(0, 20))
        tk.Label(frame, text="Value:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=5)
        ttk.Entry(frame, textvariable=self.volume_input_var, font=('Helvetica', 16), justify='center').pack(pady=5, ipady=5)
        units = ['Liters', 'Cubic Meters', 'Milliliters', 'US Gallons', 'Cubic Feet']
        tk.Label(frame, text="From:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.volume_from_var, units).pack(pady=5)
        tk.Label(frame, text="To:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.volume_to_var, units).pack(pady=5)
        ttk.Button(frame, text="Convert", command=self.convert_volume, style='Welcome.TButton').pack(pady=20, ipadx=10)
        tk.Label(frame, textvariable=self.volume_result_var, font=('Helvetica', 18, 'bold'), fg=self.COLOR_EQUAL, bg=self.BG_DARK).pack(pady=10)

    def convert_volume(self):
        try:
            value = self.volume_input_var.get()
            from_unit = self.volume_from_var.get()
            to_unit = self.volume_to_var.get()
            factors = {'Liters': 1.0, 'Cubic Meters': 1000.0, 'Milliliters': 0.001, 'US Gallons': 3.78541, 'Cubic Feet': 28.3168}
            base_val = value * factors[from_unit]
            result = base_val / factors[to_unit]
            self.volume_result_var.set(f"Result: {result:.6f} {to_unit}")
        except Exception:
            self.volume_result_var.set("Error: Invalid input")
            messagebox.showerror("Conversion Error", "Please enter a valid number for Volume.")

    def create_weight_converter(self, frame):
        tk.Label(frame, text="Weight Converter", font=('Helvetica', 24, 'bold'), fg=self.COLOR_ACCENT, bg=self.BG_DARK).pack(pady=(0, 20))
        tk.Label(frame, text="Value:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=5)
        ttk.Entry(frame, textvariable=self.weight_input_var, font=('Helvetica', 16), justify='center').pack(pady=5, ipady=5)
        units = ['Kilograms', 'Grams', 'Milligrams', 'Pounds', 'Ounces', 'Metric Tons']
        tk.Label(frame, text="From:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.weight_from_var, units).pack(pady=5)
        tk.Label(frame, text="To:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.weight_to_var, units).pack(pady=5)
        ttk.Button(frame, text="Convert", command=self.convert_weight, style='Welcome.TButton').pack(pady=20, ipadx=10)
        tk.Label(frame, textvariable=self.weight_result_var, font=('Helvetica', 18, 'bold'), fg=self.COLOR_EQUAL, bg=self.BG_DARK).pack(pady=10)

    def convert_weight(self):
        try:
            value = self.weight_input_var.get()
            from_unit = self.weight_from_var.get()
            to_unit = self.weight_to_var.get()
            factors = {'Kilograms': 1.0, 'Grams': 0.001, 'Milligrams': 0.000001, 'Pounds': 0.453592, 'Ounces': 0.0283495, 'Metric Tons': 1000.0}
            base_val = value * factors[from_unit]
            result = base_val / factors[to_unit]
            self.weight_result_var.set(f"Result: {result:.6f} {to_unit}")
        except Exception:
            self.weight_result_var.set("Error: Invalid input")
            messagebox.showerror("Conversion Error", "Please enter a valid number for Weight.")

    def create_temperature_converter(self, frame):
        tk.Label(frame, text="Temperature Converter", font=('Helvetica', 24, 'bold'), fg=self.COLOR_ACCENT, bg=self.BG_DARK).pack(pady=(0, 20))
        tk.Label(frame, text="Value:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=5)
        ttk.Entry(frame, textvariable=self.temp_input_var, font=('Helvetica', 16), justify='center').pack(pady=5, ipady=5)
        units = ['Celsius', 'Fahrenheit', 'Kelvin']
        tk.Label(frame, text="From:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.temp_from_var, units).pack(pady=5)
        tk.Label(frame, text="To:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.temp_to_var, units).pack(pady=5)
        ttk.Button(frame, text="Convert", command=self.convert_temperature, style='Welcome.TButton').pack(pady=20, ipadx=10)
        tk.Label(frame, textvariable=self.temp_result_var, font=('Helvetica', 18, 'bold'), fg=self.COLOR_EQUAL, bg=self.BG_DARK).pack(pady=10)

    def convert_temperature(self):
        try:
            value = self.temp_input_var.get()
            from_unit = self.temp_from_var.get()
            to_unit = self.temp_to_var.get()
            result = 0.0
            if from_unit == 'Fahrenheit':
                base_val = (value - 32) * 5/9
            elif from_unit == 'Kelvin':
                base_val = value - 273.15
            else:
                base_val = value
            if to_unit == 'Fahrenheit':
                result = (base_val * 9/5) + 32
            elif to_unit == 'Kelvin':
                result = base_val + 273.15
            else:
                result = base_val
            self.temp_result_var.set(f"Result: {result:.4f} {to_unit[0]}")
        except Exception as e:
            self.temp_result_var.set("Error: Invalid input")
            messagebox.showerror("Conversion Error", "Please enter a valid number.")

    def create_speed_converter(self, frame):
        tk.Label(frame, text="Speed Converter", font=('Helvetica', 24, 'bold'), fg=self.COLOR_ACCENT, bg=self.BG_DARK).pack(pady=(0, 20))
        tk.Label(frame, text="Value:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=5)
        ttk.Entry(frame, textvariable=self.speed_input_var, font=('Helvetica', 16), justify='center').pack(pady=5, ipady=5)
        units = ['Meters per Second', 'Kilometers per Hour', 'Miles per Hour', 'Knots']
        tk.Label(frame, text="From:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.speed_from_var, units).pack(pady=5)
        tk.Label(frame, text="To:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.speed_to_var, units).pack(pady=5)
        ttk.Button(frame, text="Convert", command=self.convert_speed, style='Welcome.TButton').pack(pady=20, ipadx=10)
        tk.Label(frame, textvariable=self.speed_result_var, font=('Helvetica', 18, 'bold'), fg=self.COLOR_EQUAL, bg=self.BG_DARK).pack(pady=10)

    def convert_speed(self):
        try:
            value = self.speed_input_var.get()
            from_unit = self.speed_from_var.get()
            to_unit = self.speed_to_var.get()
            factors = {'Meters per Second': 1.0, 'Kilometers per Hour': 0.277778, 'Miles per Hour': 0.44704, 'Knots': 0.514444}
            base_val = value * factors[from_unit]
            result = base_val / factors[to_unit]
            self.speed_result_var.set(f"Result: {result:.6f} {to_unit}")
        except Exception:
            self.speed_result_var.set("Error: Invalid input")
            messagebox.showerror("Conversion Error", "Please enter a valid number for Speed.")

    def create_pressure_converter(self, frame):
        tk.Label(frame, text="Pressure Converter", font=('Helvetica', 24, 'bold'), fg=self.COLOR_ACCENT, bg=self.BG_DARK).pack(pady=(0, 20))
        tk.Label(frame, text="Value:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=5)
        ttk.Entry(frame, textvariable=self.pressure_input_var, font=('Helvetica', 16), justify='center').pack(pady=5, ipady=5)
        units = ['Pascal (Pa)', 'Bar', 'Atmosphere (atm)', 'PSI']
        tk.Label(frame, text="From:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.pressure_from_var, units).pack(pady=5)
        tk.Label(frame, text="To:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.pressure_to_var, units).pack(pady=5)
        ttk.Button(frame, text="Convert", command=self.convert_pressure, style='Welcome.TButton').pack(pady=20, ipadx=10)
        tk.Label(frame, textvariable=self.pressure_result_var, font=('Helvetica', 18, 'bold'), fg=self.COLOR_EQUAL, bg=self.BG_DARK).pack(pady=10)

    def convert_pressure(self):
        try:
            value = self.pressure_input_var.get()
            from_unit = self.pressure_from_var.get()
            to_unit = self.pressure_to_var.get()
            factors = {'Pascal (Pa)': 1.0, 'Bar': 100000.0, 'Atmosphere (atm)': 101325.0, 'PSI': 6894.76}
            base_val = value * factors[from_unit]
            result = base_10_val / factors[to_unit]
            self.pressure_result_var.set(f"Result: {result:.6f} {to_unit}")
        except Exception:
            self.pressure_result_var.set("Error: Invalid input")
            messagebox.showerror("Conversion Error", "Please enter a valid number for Pressure.")

    def create_power_converter(self, frame):
        tk.Label(frame, text="Power Converter", font=('Helvetica', 24, 'bold'), fg=self.COLOR_ACCENT, bg=self.BG_DARK).pack(pady=(0, 20))
        tk.Label(frame, text="Value:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=5)
        ttk.Entry(frame, textvariable=self.power_input_var, font=('Helvetica', 16), justify='center').pack(pady=5, ipady=5)
        units = ['Watts', 'Kilowatts', 'Metric Horsepower (PS)', 'Imperial Horsepower (hp)']
        tk.Label(frame, text="From:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.power_from_var, units).pack(pady=5)
        tk.Label(frame, text="To:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.power_to_var, units).pack(pady=5)
        ttk.Button(frame, text="Convert", command=self.convert_power, style='Welcome.TButton').pack(pady=20, ipadx=10)
        tk.Label(frame, textvariable=self.power_result_var, font=('Helvetica', 18, 'bold'), fg=self.COLOR_EQUAL, bg=self.BG_DARK).pack(pady=10)

    def convert_power(self):
        try:
            value = self.power_input_var.get()
            from_unit = self.power_from_var.get()
            to_unit = self.power_to_var.get()
            factors = {'Watts': 1.0, 'Kilowatts': 1000.0, 'Metric Horsepower (PS)': 735.499, 'Imperial Horsepower (hp)': 745.7}
            base_val = value * factors[from_unit]
            result = base_val / factors[to_unit]
            self.power_result_var.set(f"Result: {result:.6f} {to_unit.split(' ')[0]}")
        except Exception:
            self.power_result_var.set("Error: Invalid input")
            messagebox.showerror("Conversion Error", "Please enter a valid number for Power.")

    def create_num_sys_converter(self, frame):
        tk.Label(frame, text="Number System Converter", font=('Helvetica', 24, 'bold'), fg=self.COLOR_ACCENT, bg=self.BG_DARK).pack(pady=(0, 20))
        tk.Label(frame, text="Input Value:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=5)
        ttk.Entry(frame, textvariable=self.num_sys_input_var, font=('Helvetica', 16), justify='center').pack(pady=5, ipady=5)
        systems = ['Decimal', 'Binary', 'Hexadecimal', 'Octal']
        tk.Label(frame, text="From Base:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.num_sys_from_var, systems).pack(pady=5)
        tk.Label(frame, text="To Base:", font=('Helvetica', 16), fg=self.FG_TEXT, bg=self.BG_DARK).pack(pady=10)
        self.create_unit_select_button(frame, self.num_sys_to_var, systems).pack(pady=5)
        ttk.Button(frame, text="Convert", command=self.convert_num_sys, style='Welcome.TButton').pack(pady=20, ipadx=10)
        tk.Label(frame, textvariable=self.num_sys_result_var, font=('Helvetica', 18, 'bold'), fg=self.COLOR_EQUAL, bg=self.BG_DARK).pack(pady=10)

    def convert_num_sys(self):
        try:
            value_str = self.num_sys_input_var.get().strip()
            from_base = self.num_sys_from_var.get()
            to_base = self.num_sys_to_var.get()
            bases = {'Decimal': 10, 'Binary': 2, 'Hexadecimal': 16, 'Octal': 8}
            base_10_val = int(value_str, bases[from_base])

            if to_base == 'Decimal':
                result = str(base_10_val)
            elif to_base == 'Binary':
                result = bin(base_10_val)[2:]
            elif to_base == 'Octal':
                result = oct(base_10_val)[2:]
            elif to_base == 'Hexadecimal':
                result = hex(base_10_val)[2:].upper()
            self.num_sys_result_var.set(f"Result: {result}")
        except ValueError:
            self.num_sys_result_var.set("Error: Invalid digits for base")
            messagebox.showerror("Conversion Error", "The input contains invalid digits for the selected source base.")
        except Exception:
            self.num_sys_result_var.set("Error: Invalid input")

    # --- ANIMATION FUNCTIONS (Unchanged) ---
    def animate_button_press(self, button):
        button.configure(style='Eq.TButton')
        self.master.update_idletasks()

    def animate_button_release(self, button):
        time.sleep(0.05)
        if button.cget("text") == "=":
            button.configure(style='Eq.TButton')
        else:
            button.configure(style='TButton', background=self.COLOR_ACCENT if button.cget("text") in ['sin', 'cos', 'tan', 'log', 'sqrt', 'x^y', 'C', 'CE', 'AC'] else self.BG_LIGHT)
        self.master.update_idletasks()


if __name__ == "__main__":
    # Check if running in Google Colab or a similar headless environment
    if 'google.colab' in sys.modules:
        print("Tkinter GUI cannot be displayed in this environment (e.g., Google Colab).")
        print("To run the GUI, execute this script in a local Python environment.")
    else:
        root = tk.Tk()
        app = CalculatorApp(root)
        root.mainloop()