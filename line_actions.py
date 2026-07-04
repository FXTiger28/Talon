# File: line_actions.py
# Place this in your Talon user folder

from talon import Context, Module, actions, app

mod = Module()
ctx = Context()

@mod.action_class
class Actions:
    def insert_line():
        """Delete current line and paste clipboard content"""
        actions.key("home shift-end delete ctrl-v")

    def highlight_line():
        """Highlight (select and copy) current line"""
        actions.key("home shift-end ctrl-c")

    def snip_line():
        """Cut (select and delete) current line"""
        actions.key("home shift-end ctrl-x")

    def clear_line():
        """Clear (select and delete) current line"""
        actions.key("home shift-end backspace")

    def make_space():
        # two newlines
        actions.key("enter enter")
        actions.sleep("100ms")  # small guard against slow UIs
        # move cursor up one line (Up Arrow)
        actions.key("up")