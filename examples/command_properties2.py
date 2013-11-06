# command_properties.py
import tkinter as tk
from tkinter import messagebox
import pygubu


class MyApplication(pygubu.TkApplication):

    def _create_ui(self):
        #1: Create a builder
        self.builder = builder = pygubu.Builder()

        #2: Load an ui file
        builder.add_from_file('command_properties.ui')

        #3: Create the widget using self.master as parent
        self.mainwindow = builder.get_object('mainwindow', self.master)

        # Connect method callbacks
        builder.connect_callbacks(self)


    # define the method callbacks
    def on_button1_clicked(self):
        messagebox.showinfo('Message', 'You clicked Button 1')

    def on_button2_clicked(self):
        messagebox.showinfo('Message', 'You clicked Button 2')

    def on_button3_clicked(self):
        messagebox.showinfo('Message', 'You clicked Button 3')


if __name__ == '__main__':
    root = tk.Tk()
    app = MyApplication(root)
    app.run()
