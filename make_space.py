from talon import Module, actions, app

mod = Module()

@mod.action_class
class Actions:
    def new_title():
        """Insert a blank line and move cursor up to that new blank line."""

        # Strategy A: simple two newlines + Up
        actions.key("enter enter")
        actions.sleep("120ms")

        # Try edit-level up first (works better in some apps)
        actions.edit.up()
        actions.sleep("60ms")

