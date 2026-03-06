"""
Smart Expense Analyzer - Tkinter UI Logic
Contains the main GUI application class and UI components.
"""

import tkinter as tk
from tkinter import ttk, messagebox


class ExpenseAnalyzerApp:
    """Main Tkinter application for the Smart Expense Analyzer."""

    def __init__(self):
        """Initialize the application window and components."""
        self.root = tk.Tk()
        self.root.title("Smart Expense Analyzer")
        self.root.geometry("800x600")
        
        self._setup_ui()

    def _setup_ui(self):
        """Set up the user interface components."""
        # Create main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure grid weights for responsive design
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)

        # Header
        header_label = ttk.Label(
            main_frame, 
            text="Smart Expense Analyzer", 
            font=("Helvetica", 18, "bold")
        )
        header_label.grid(row=0, column=0, columnspan=3, pady=10)

        # Create notebook (tabs)
        notebook = ttk.Notebook(main_frame)
        notebook.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)

        # Add tabs
        self._create_dashboard_tab(notebook)
        self._create_add_expense_tab(notebook)
        self._create_reports_tab(notebook)
        self._create_insights_tab(notebook)

        # Status bar
        status_bar = ttk.Label(
            main_frame, 
            text="Ready", 
            relief=tk.SUNKEN, 
            anchor=tk.W
        )
        status_bar.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)

    def _create_dashboard_tab(self, notebook):
        """Create the dashboard tab."""
        dashboard_frame = ttk.Frame(notebook)
        notebook.add(dashboard_frame, text="Dashboard")

        label = ttk.Label(dashboard_frame, text="Dashboard", font=("Helvetica", 14, "bold"))
        label.pack(pady=20)

        info_text = tk.Text(dashboard_frame, height=15, width=80)
        info_text.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        info_text.insert(tk.END, "Welcome to Smart Expense Analyzer!\n\n")
        info_text.insert(tk.END, "This is your dashboard where you can view:\n")
        info_text.insert(tk.END, "• Total expenses\n")
        info_text.insert(tk.END, "• Monthly summaries\n")
        info_text.insert(tk.END, "• Spending trends\n")
        info_text.config(state=tk.DISABLED)

    def _create_add_expense_tab(self, notebook):
        """Create the add expense tab."""
        expense_frame = ttk.Frame(notebook)
        notebook.add(expense_frame, text="Add Expense")

        label = ttk.Label(expense_frame, text="Add New Expense", font=("Helvetica", 14, "bold"))
        label.pack(pady=20)

        # Form frame
        form_frame = ttk.Frame(expense_frame)
        form_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

        # Amount
        ttk.Label(form_frame, text="Amount:").grid(row=0, column=0, sticky=tk.W, pady=5)
        amount_entry = ttk.Entry(form_frame, width=30)
        amount_entry.grid(row=0, column=1, pady=5, padx=10)

        # Category
        ttk.Label(form_frame, text="Category:").grid(row=1, column=0, sticky=tk.W, pady=5)
        category_var = tk.StringVar()
        category_combo = ttk.Combobox(
            form_frame, 
            textvariable=category_var, 
            values=["Food", "Transport", "Entertainment", "Utilities", "Other"],
            width=28
        )
        category_combo.grid(row=1, column=1, pady=5, padx=10)

        # Description
        ttk.Label(form_frame, text="Description:").grid(row=2, column=0, sticky=tk.W, pady=5)
        description_entry = ttk.Entry(form_frame, width=30)
        description_entry.grid(row=2, column=1, pady=5, padx=10)

        # Date
        ttk.Label(form_frame, text="Date:").grid(row=3, column=0, sticky=tk.W, pady=5)
        date_entry = ttk.Entry(form_frame, width=30)
        date_entry.grid(row=3, column=1, pady=5, padx=10)

        # Button frame
        button_frame = ttk.Frame(expense_frame)
        button_frame.pack(pady=20)

        add_button = ttk.Button(
            button_frame, 
            text="Add Expense",
            command=lambda: self._on_add_expense(amount_entry, category_var, description_entry, date_entry)
        )
        add_button.pack(side=tk.LEFT, padx=5)

        clear_button = ttk.Button(button_frame, text="Clear")
        clear_button.pack(side=tk.LEFT, padx=5)

    def _create_reports_tab(self, notebook):
        """Create the reports tab."""
        reports_frame = ttk.Frame(notebook)
        notebook.add(reports_frame, text="Reports")

        label = ttk.Label(reports_frame, text="Reports", font=("Helvetica", 14, "bold"))
        label.pack(pady=20)

        # Report options
        options_frame = ttk.Frame(reports_frame)
        options_frame.pack(pady=10, padx=20, fill=tk.BOTH)

        ttk.Label(options_frame, text="Select Report Type:").pack(anchor=tk.W, pady=5)
        
        report_var = tk.StringVar()
        report_options = ["Monthly Summary", "Category Breakdown", "Expense Trends", "Custom Range"]
        for option in report_options:
            ttk.Radiobutton(options_frame, text=option, variable=report_var, value=option).pack(anchor=tk.W)

        ttk.Button(options_frame, text="Generate Report").pack(pady=10)

    def _create_insights_tab(self, notebook):
        """Create the insights tab."""
        insights_frame = ttk.Frame(notebook)
        notebook.add(insights_frame, text="Insights")

        label = ttk.Label(insights_frame, text="Spending Insights", font=("Helvetica", 14, "bold"))
        label.pack(pady=20)

        insights_text = tk.Text(insights_frame, height=15, width=80)
        insights_text.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        insights_text.insert(tk.END, "Insights will appear here:\n\n")
        insights_text.insert(tk.END, "• AI-powered spending analysis\n")
        insights_text.insert(tk.END, "• Budget recommendations\n")
        insights_text.insert(tk.END, "• Spending patterns\n")
        insights_text.insert(tk.END, "• Cost reduction suggestions\n")
        insights_text.config(state=tk.DISABLED)

    def _on_add_expense(self, amount_entry, category_var, description_entry, date_entry):
        """Handle adding a new expense."""
        amount = amount_entry.get()
        category = category_var.get()
        description = description_entry.get()
        date = date_entry.get()

        if not amount or not category:
            messagebox.showwarning("Validation Error", "Please fill in all required fields.")
            return

        messagebox.showinfo("Success", f"Expense added: {category} - ${amount}")

    def run(self):
        """Start the application."""
        self.root.mainloop()
