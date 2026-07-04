from talon import Module, actions

mod = Module()

@mod.action_class
class Actions:
    def excel_tab_first():
        """Go to the first worksheet tab."""
        for _ in range(50):
            actions.key("ctrl-pageup")
            actions.sleep("30ms")

    def excel_tab_last():
        """Go to the last worksheet tab."""
        for _ in range(50):
        # big overkill, but fast & safe
            actions.key("ctrl-pagedown")
            actions.sleep("30ms")

    def excel_tab_duplicate():
        """Duplicate current sheet (Home → Format → Move or Copy → Create a copy)."""
        actions.key("alt-h")
        actions.key("o")
        actions.key("m")          # Home → Format → Move or Copy
        actions.sleep("200ms")
        actions.key("tab")      # Toggle 'Create a copy' (English UI)
        actions.sleep("150ms")
        actions.key("space")      # Toggle 'Create a copy' (English UI)
        actions.sleep("150ms")       
        actions.key("enter")      # Confirm

    def excel_tab_rename():
        """Rename current sheet and place cursor in the name field."""
        # Home → Format → Rename Sheet
        actions.key("alt-h")
        actions.key("o")
        actions.key("r")

    def excel_tab_delete():
        """Delete current sheet."""
        # Home → Delete → Delete Sheet
        actions.key("alt-h")
        actions.sleep("150ms")        
        actions.key("d")
        actions.sleep("150ms")        
        actions.key("s")

    def excel_tab_move_left():
        """Move current sheet one position to the left."""
        # Context menu on sheet tab → Move or Copy → move up one
        actions.key("shift-f10")   # open context menu
        actions.sleep("150ms")
        actions.key("m")           # Move or Copy
        actions.sleep("200ms")
        actions.key("up")          # one position left
        actions.sleep("80ms")
        actions.key("enter")

    def excel_tab_move_right():
        """Move current sheet one position to the right."""
        actions.key("shift-f10")
        actions.sleep("150ms")
        actions.key("m")
        actions.sleep("200ms")
        actions.key("down")        # one position right
        actions.sleep("80ms")
        actions.key("enter")

    def excel_tab_goto_number(n: int):
        """Jump to sheet by number (1 = first from left)."""
        # Clamp
        if n < 1:
            n = 1

        # Go to first sheet (brute-force but robust)
        for _ in range(50):
            actions.key("ctrl-pageup")
            actions.sleep("20ms")

        # Move (n-1) tabs right
        for _ in range(n - 1):
            actions.key("ctrl-pagedown")
            actions.sleep("40ms")

