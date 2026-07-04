# File: _actions.py
# Place this in your Talon user folder

from talon import ctrl, actions, Module

import datetime

mod = Module()

@mod.action_class
class Actions:
    def insert_today():
        """Insert today's date in DD-MM-YYYY format"""
        today = datetime.date.today().strftime("%d-%m-%Y")
        actions.insert(today)

    def insert_today2():
        """Insert today's date in YYYY-MM-DD format"""
        today = datetime.date.today().strftime("%Y-%m-%d")
        actions.insert(today)

    def insert_time():
        """Insert the current time in HH:MM format (24-hour)"""
        now = datetime.datetime.now().strftime("%H:%M")
        actions.insert(now)
        actions.key("ctrl-enter")

    def switch_to_second_last_window():
        """Hold Alt, press Tab twice, then release Alt (second last window)."""
        # Press and hold Alt
        actions.key("alt:down")
        actions.sleep("200ms")   # short pause to let the task switcher appear

        # Press Tab once to show the switcher, then again to move to the previous window
        actions.key("tab")
        actions.sleep("200ms")
        actions.key("tab")

        # Release Alt to confirm
        actions.key("alt:up")
          
