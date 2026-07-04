# Place in: %APPDATA%\Talon\user\excel_actions.py
from talon import Module, actions

mod = Module()

@mod.action_class
class Actions:
    def excel_next_tabs(n: int):
        """Move n tabs to the right"""
        for _ in range(n):
            actions.key("ctrl-pagedown")
            actions.sleep("100ms")

    def excel_previous_tabs(n: int):
        """Move n tabs to the left"""
        for _ in range(n):
            actions.key("ctrl-pageup")
            actions.sleep("100ms")
                
    def insert_one():
        """Type 1 and confirm the edit with Ctrl+Enter"""
        # insert() is layout-safe and more reliable than key("1")
        actions.insert("1")
        actions.sleep("200ms")
        actions.key("ctrl-enter")

    def insert_zero():
        """Type 0 and confirm the edit with Ctrl+Enter"""
        actions.insert("0")
        actions.sleep("200ms")
        actions.key("ctrl-enter")

    def insert_minus_one():
        """Type -1 and confirm the edit with Ctrl+Enter"""
        actions.insert("-1")
        actions.sleep("200ms")
        actions.key("ctrl-enter")

    def paste_values_excel():
        """Paste as values in Excel"""
        actions.key("ctrl-alt-v")
        actions.sleep("200ms")
        actions.key("v")
        actions.sleep("100ms")
        actions.key("enter")

    def copy_line_below():
        """Select 8 cells to the right, move down one, and copy (Ctrl+D) in Excel."""
        # extend selection 8 cells to the right
        for _ in range(8):
            actions.key("shift-right")
            actions.sleep("40ms")   # small delay helps Excel keep up

        # move one row down (without Shift, to move caret)
        actions.key("shift-down")
        actions.sleep("100ms")

        # fill down (Ctrl + D)
        actions.key("ctrl-d")

    # Optional debug helper so you can verify this file is loaded
    def debug_ping():
        """Types [PING] to confirm action dispatch"""
        actions.insert("[PING]")

