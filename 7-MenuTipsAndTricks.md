# Creating a Menu

Before a menu can become visible, some py code must be added manually into the app.py file e.g.:

`self.mainmenu =  menu = builder.get_object('Menu_1')      # Menu_1 = std name`

`e=self.set_menu(menu)  `

`e=builder.connect_callbacks(self) `


To create a menu you can use the following widgets: Menu, Menuitem.Command, Menuitem.Checkbutton, Menuitem.Radiobutton, Menuitem.Submenu and Menuitem.Separator.

See the following example:

![img1](img/menu_01.png)

Interface file: [menu.ui](examples/menu.ui)

## Adding the menu to the main window

```python

    # menu.py
    import tkinter as tk
    from tkinter import messagebox
    import pygubu
  
    class MyApplication(pygubu.TkApplication):
  
        def _create_ui(self):
            #1: Create a builder
            self.builder = builder = pygubu.Builder()
  
            #2: Load an ui file
            builder.add_from_file('menu.ui')
  
            #3: Create the widget using self.master as parent
            self.mainwindow = builder.get_object('mainwindow', self.master)
  
            # Set main menu
            self.mainmenu = menu = builder.get_object('mainmenu', self.master)
            self.set_menu(menu)

    if __name__ == '__main__':
        root = tk.Tk()
        app = MyApplication(root)
        app.run()
```

## Reacting to menu clicks

To respond to menu actions you must set the callback function name on the **command** property of the Menuitem widget.

Remember to call the function **connect_callbacks** on the builder object to connect the callbacks defined.

Additionaly for Menuitems, there is an extra property called **command_id_arg**. If is set to True, the callback function will be called with the widget **Id** as an extra argument. If is set to False, no extra argument is added to the call.

_Example 1_, configuring callback function with extra argument:

![img1](img/menu_02.png)

Code:

```python

    ...
    class MyApplication(pygubu.TkApplication):
        def _create_ui(self):
            ...
            # Configure callbacks
            builder.connect_callbacks(self)

        def on_mfile_item_clicked(self, itemid):
            if itemid == 'mfile_open':
                messagebox.showinfo('File', 'You clicked Open menuitem')

            if itemid == 'mfile_quit':
                messagebox.showinfo('File', 'You clicked Quit menuitem. Byby')
                self.quit();
    ...
```

_Example 2_, configuring callback function with no additinal arguments:

![img1](img/menu_03.png)

Code:

```python

    ...
    class MyApplication(pygubu.TkApplication):
        def _create_ui(self):
            ...
            # Configure callbacks
            builder.connect_callbacks(self)

        def on_about_clicked(self):
                messagebox.showinfo('About', 'You clicked About menuitem')
    ...
```

Full example code: [menu.py](examples/menu.py)

