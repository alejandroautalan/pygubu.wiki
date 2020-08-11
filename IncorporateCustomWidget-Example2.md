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

![img2](incorporate_custom_widget/preferences1.png)

Close and restart pygubu-designer, the new widget will be available in the widget toolbar.

![img2](incorporate_custom_widget/toolbar1.png)

Now edit and create your main UI file.


```python
# file: myapp.py

import os
import pygubu


PROJECT_PATH = os.path.dirname(__file__)
PROJECT_UI = os.path.join(PROJECT_PATH, "main.ui")


class MyApp:
    def __init__(self):
        self.builder = builder = pygubu.Builder()
        builder.add_resource_path(PROJECT_PATH)
        builder.add_from_file(PROJECT_UI)
        self.mainwindow = builder.get_object('mainwindow')
        builder.connect_callbacks(self)
    

    def run(self):
        self.mainwindow.mainloop()

if __name__ == '__main__':
    app = MyApp()
    app.run()
```

file: main.ui
```xml
<?xml version='1.0' encoding='utf-8'?>
<interface>
  <object id="mainwindow" class="tk.Toplevel">
    <property name="height">200</property>
    <property name="width">200</property>
    <child>
      <object id="mainframe" class="ttk.Frame">
        <property name="height">200</property>
        <property name="padding">5</property>
        <property name="width">200</property>
        <layout>
          <property name="column">0</property>
          <property name="propagate">True</property>
          <property name="row">0</property>
        </layout>
        <child>
          <object id="Label_1" class="ttk.Label">
            <property name="padding">0 10</property>
            <property name="text" translatable="yes">A tkcalendar DateEntry Widget:</property>
            <layout>
              <property name="column">0</property>
              <property name="propagate">True</property>
              <property name="row">0</property>
            </layout>
          </object>
        </child>
        <child>
          <object id="dateentry_1" class="tkcalendarwidgets.dateentry">
            <layout>
              <property name="column">0</property>
              <property name="propagate">True</property>
              <property name="row">1</property>
            </layout>
          </object>
        </child>
      </object>
    </child>
  </object>
</interface>
```

## Requirement 2
The DateEntry widget has some options that I want to change, for example:

    DateEntry(top, width=12, background='darkblue',foreground='white', borderwidth=2, year=2010)

### Option 1 - Use code

```python
# file: myapp.py

import os
import pygubu


PROJECT_PATH = os.path.dirname(__file__)
PROJECT_UI = os.path.join(PROJECT_PATH, "issue196.ui")


class MyApp:
    def __init__(self):
        self.builder = builder = pygubu.Builder()
        builder.add_resource_path(PROJECT_PATH)
        builder.add_from_file(PROJECT_UI)
        self.mainwindow = builder.get_object('mainwindow')
        builder.connect_callbacks(self)
    

    def run(self):
        self.mainwindow.mainloop()

if __name__ == '__main__':
    app = MyApp()
    app.run()
```
