"""
Smart Expense Analyzer - GUI Entry Point
Main entry point for launching the Tkinter GUI application.
"""

from ui.app import ExpenseAnalyzerApp


def main():
    """Initialize and run the Tkinter GUI application."""
    app = ExpenseAnalyzerApp()
    app.run()


if __name__ == "__main__":
    main()
