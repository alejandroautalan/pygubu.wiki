#pathchooserdemo.py

import tkinter as tk
from tkinter import messagebox

import pygubu


class MyApp:
    def __init__(self):
        self.builder = builder = pygubu.Builder()
        builder.add_from_file('pathchooserdemo.ui')

        self.mainwindow = builder.get_object('mainwindow')
        self.filepath = builder.get_object('filepath')

        builder.connect_callbacks(self)

    def on_path_changed(self, event=None):
        # Get the path choosed by the user
        path = self.filepath.cget('path')
        # show the path
        messagebox.showinfo('You choosed:', path)
        
    def run(self):
        self.mainwindow.mainloop()


if __name__ == '__main__':
    app = MyApp()
    app.run()

