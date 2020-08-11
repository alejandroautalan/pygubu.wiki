# How to Incorporate a custom widget - Example 2

This is another example of incorporating a custom widget in pygubu-designer (please read this first [[Incorporating a custom widget|IncorporateCustomWidget]])

## Requirement 1

I want to use DateEntry widget from [tkcalendar](https:///pypi.org/project/tkcalendar) in pygubu-designer.

### Roadmap

* Identify widget class name: **DateEntry**
* Define your builder class name: **DateEntryBuilder**
* Define your builder module name: **tkcalendarwidgets.py**
* Define unique identifier for widget (common pattern: builder_module_name.widget_name): **tkcalendarwidgets.dateentry**

### Project structure

```
myapp/
    tkcalendarwidgets.py
    main.ui
    myapp.py
```

Where tkcalendarwidgets.py has the definition of the builder classes:

```python
# file: tkcalendarwidgets.py

from tkcalendar import Calendar, DateEntry
from pygubu import BuilderObject, register_widget


class DateEntryBuilder(BuilderObject):
    class_ = DateEntry


register_widget('tkcalendarwidgets.dateentry', DateEntryBuilder,
                'DateEntry', ('ttk', 'My Tkcalendar widgets'))
```
Here I register the builder class with: **tkcalendarwidgets.dateentry** where **tkcalendarwidgets** is the python module name and **dateentry** a unique widget name that I choosed.
(Remember, if you change the classname of the builder, you will need to manually modify the xml ui file or create a new one)

Once the tkcalendarwidgets module is finished: open pygubu-designer go to Edit > Preferences > Custom Widgets click '+' add button, select tkcalendarwidgets.py module.

![preferences](incorporate_custom_widget/preferences1.png)

Close and restart pygubu-designer, the new widget will be available in the widget toolbar.

![toolbar](incorporate_custom_widget/toolbar1.png)

Now edit and create your main UI file.

Files for this section:
* [requirements.txt](examples/myapp1/requirements.txt)
* [tkcalendarwidgets.py](examples/myapp1/tkcalendarwidgets.py)
* [myapp.py](examples/myapp1/testapp.py)
* [main.ui](examples/myapp1/main.ui)


## Requirement 2
The DateEntry widget has some options that I want to change, for example:

    DateEntry(top, width=12, background='darkblue',foreground='white', borderwidth=2, year=2010)

### Option 1 - Quick and dirty: try to use code

In code, you can get a reference to the widget and modify its properties.

```python
# file: myapp.py

# ...

class MyApp:
    def __init__(self):
        self.builder = builder = pygubu.Builder()
        builder.add_resource_path(PROJECT_PATH)
        builder.add_from_file(PROJECT_UI)
        self.mainwindow = builder.get_object('mainwindow')
        builder.connect_callbacks(self)
        
        dateentry = builder.get_object('dateentry_1')
        dateentry.configure(width=12,
                            background='darkblue',
                            foreground='white',
                            borderwidth=2)
    
# ...
```

### Option 2 - The widget uses some standard tk options for configuration

If the widget uses some standar tk options for configure itself, you can define them
in the Builder class. 
Documentation for DateEntry sais that it supports the following options.

Standar options: cursor, font, borderwidth, state, foreground, background,
selectbackground, selectforeground

Specific options: disabledbackground, disabledforeground

Note: this options names are common to Tk and already defined in pygubu-designer.
So you can add them to the class definition and pygubu-designer will display them.

Edit the builder class and add the OPTIONS_STANDARD and OPTIONS_SPECIFIC properties.

```python
# file: tkcalendarwidgets.py

# ...

class DateEntryBuilder(BuilderObject):
    class_ = DateEntry
    
    OPTIONS_STANDARD = ('cursor', 'font', 'borderwidth', 'state',
                        'foreground', 'background', 'selectbackground',
                        'selectforeground')
    OPTIONS_SPECIFIC =  ('disabledbackground', 'disabledforeground')
    properties = OPTIONS_STANDARD + OPTIONS_SPECIFIC

# ...
```

Run the designer again and edit the main program:

![screen1](incorporate_custom_widget/screen1.png)

Files for this section:
* [requirements.txt](examples/myapp2/requirements.txt)
* [tkcalendarwidgets.py](examples/myapp2/tkcalendarwidgets.py)
* [myapp.py](examples/myapp2/testapp.py)
* [main.ui](examples/myapp2/main.ui)



### Option 3 - Widget specific options


Specific options: year, month, day, headersbackground, headersforeground






