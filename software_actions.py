# File: software_actions.py
# Place this in your Talon user folder

from talon import ctrl, actions, Module

mod = Module()

@mod.action_class
class SoftwareActions:
    def beam_area():
        """Take a screenshot"""
        ctrl.mouse_move(690, 1057)
        actions.sleep("500ms")
        ctrl.mouse_click(button=0)

 