#demo1.py
from __future__ import print_function
try:
    import tkinter as tk
except:
    import Tkinter as tk
import pygubu


class Application:
    def __init__(self):
        self.builder = builder = pygubu.Builder()
        builder.add_from_file('demo2.ui')
        self.mainwindow = builder.get_object('mainwindow')

        # Connect Delete event to a toplevel window
        self.mainwindow.protocol("WM_DELETE_WINDOW", self.on_close_window)
        
    def on_close_window(self, event=None):
        print('On close window')
        
        # Call destroy on toplevel to finish program
        self.mainwindow.destroy()
        
    def run(self):
        self.mainwindow.mainloop()


if __name__ == '__main__':
    app = Application()
    app.run()
