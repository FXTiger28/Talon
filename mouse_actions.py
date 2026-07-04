# File: mouse_actions.py
# Place this in your Talon user folder

from talon import ctrl, actions, Module

mod = Module()

@mod.action_class
class MouseActions:
    def click_right():
        """right click the mouse"""     
        ctrl.mouse_click(button=1)

    def center_click():
        """Move to center and click"""
        ctrl.mouse_move(960, 540)
        actions.sleep("500ms")
        ctrl.mouse_click(button=0)

    def taylor():
        """Go to first excel file"""
        ctrl.mouse_move(165, 1057)
        actions.sleep("500ms")
        ctrl.mouse_click(button=0)

    def beam_area():
        """Take a screenshot"""
        ctrl.mouse_move(692, 1057)
        actions.sleep("500ms")
        ctrl.mouse_click(button=0)        
        
    def click_nana():
        """Move to top-right X button and left click to close window"""
        ctrl.mouse_move(1895, 15)
        actions.sleep("100ms")
        ctrl.mouse_click(button=0)

    def click_squeeze():
        """Move to resize button and left click to resize window"""
        ctrl.mouse_move(1850, 15)
        actions.sleep("300ms")
        ctrl.mouse_click(button=0)

    def click_squeeze2():
        """Move to resize button and left click to resize window"""
        ctrl.mouse_move(1890, 34)
        actions.sleep("300ms")
        ctrl.mouse_click(button=0)

    def click_nami():
        """Move to minimize button and left click to minimize window"""
        ctrl.mouse_move(1805, 15)
        actions.sleep("300ms")
        ctrl.mouse_click(button=0)

    def click_profiles():
        """MT4 profile button"""
        ctrl.mouse_move(1280, 1022)
        actions.sleep("300ms")
        ctrl.mouse_click(button=0)

    def click_formulabar():
        """Move to Excel formula bar and left click to activate"""
        ctrl.mouse_move(500, 234)
        actions.sleep("300ms")
        ctrl.mouse_click(button=0)

    def click_corner1():
        """Move to top-right X button and left click to close window"""
        ctrl.mouse_move(70, 20)
        actions.sleep("300ms")
        ctrl.mouse_click(button=0)   
 
    def click_corner2():
        """Move to top-right X button and left click to close window"""
        ctrl.mouse_move(1850, 20)
        actions.sleep("300ms")
        ctrl.mouse_click(button=0)  

    def click_corner3():
        """Move to top-right X button and left click to close window"""
        ctrl.mouse_move(70, 1000)
        actions.sleep("300ms")
        ctrl.mouse_click(button=0)          

    def click_corner4():
        """Move to top-right X button and left click to close window"""
        ctrl.mouse_move(1850, 1000)
        actions.sleep("300ms")
        ctrl.mouse_click(button=0)          
      