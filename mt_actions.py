# File: MT4_actions.py
# Place this in your Talon user folder

from talon import ctrl, actions, Module

mod = Module()

@mod.action_class
class Actions:
    def profile():
        ctrl.mouse_move(1280, 1022)
        actions.sleep("300ms")
        ctrl.mouse_click(button=0)

