# File: _actions.py
# Place this in your Talon user folder

from talon import ctrl, actions, Module

import datetime

mod = Module()

@mod.action_class
class Actions:
    def dictate_short():
        """Sleep Talon, open Google mic, wait, stop, then wake."""
        # Put Talon to sleep (ignore all speech)
        #actions.speech.disable()
        actions.mode.disable("command")
        actions.mode.enable("sleep")
        #actions.mimic("talon sleep")

        # Dictate...
        actions.sleep("10s")

        # Wake Talon back up
        #actions.speech.enable()
        actions.mode.disable("sleep")
        actions.mode.enable("command")

    def dictate_medium():
        """Sleep Talon, open Google mic, wait, stop, then wake."""
        # Put Talon to sleep (ignore all speech)
        actions.speech.disable()
        
        # Dictate...
        actions.sleep("30s")

        # Wake Talon back up
        actions.speech.enable()

    def dictate_long():
        """Sleep Talon, open Google mic, wait, stop, then wake."""
        # Put Talon to sleep (ignore all speech)
        actions.speech.disable()
        
        # Dictate...
        actions.sleep("60s")

        # Wake Talon back up
        actions.speech.enable()

    def microsoft_dictate():
        """Open Microsoft dictation, disable Talon, wait 10s, then re-enable Talon."""
        actions.key("super-h")
        actions.sleep("1s")
        actions.speech.disable()
        #actions.sleep("20s")       
        #actions.speech.enable()

    def microsoft_word():
        """Open Microsoft Word dictation and disable Talon"""
        ctrl.mouse_move(1674, 100)
        actions.sleep("500ms")
        ctrl.mouse_click(button=0)
        actions.speech.disable()
