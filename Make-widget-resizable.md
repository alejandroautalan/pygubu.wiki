the final layout of the widget defined in the ui file will depend on how it is configured the layout of the 'master' widget.
In your example you need to set the master as resizable:
```python
#test.py
import tkinter as tk
import pygubu

class Application:
    def __init__(self, master):

        #1: Create a builder
        self.builder = builder = pygubu.Builder()

        #2: Load an ui file
        builder.add_from_file('111.ui')

        #3: Create the widget using a master as parent
        self.mainwindow = builder.get_object('Panedwindow_1', master)

        # + Configure layout of the master. Set master resizable:
        master.rowconfigure(0, weight=1)
        master.columnconfigure(0, weight=1)
        # -

if __name__ == '__main__':
    root = tk.Tk()
    app = Application(root)
    root.mainloop()
```
Alternatively, you can use the helper class TkApplication wich contain some usefull methods, one of them, to set the master window resizable.
Here is an example of how it is used:
```python
#test2.py
import tkinter as tk
import pygubu

class MyApplication(pygubu.TkApplication):

    def _create_ui(self):
        #1: Create a builder
        self.builder = builder = pygubu.Builder()

        #2: Load an ui file
        builder.add_from_file('111.ui')

        #3: Create the widget using self.master as parent
        self.mainwindow = builder.get_object('Panedwindow_1', self.master)

        # Set root window resizable
        self.set_resizable()


if __name__ == '__main__':
    root = tk.Tk()
    app = MyApplication(root)
    app.run()
```
