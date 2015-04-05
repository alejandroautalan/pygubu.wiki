# How to Incorporate own widget (since version 0.9.7.3) [[español|IncorporateCustomWidget.es]]

> Note: this is a fairly new feature and may change in the future.

Suppose we have a custom widget and we want to incorporate it into
pygubu-designer. Our widget is called TimeWidget and lives in the
timewidget.py module. This in turn is part of our application called
customapp, and its main module is testapp.py.

The directory structure is as follows:

```
customapp/
  timewidget.py
  testapp.py
```

In the first instance we will make pygubu-designer recognize our widget
so it can be used to create interfaces, regardless of the
specific options of the widget.

The code for TimeWidget can be seen [here](examples/customapp/timewidget.py).
It is a class that derives from ttk.Frame
and allows you to enter hours, minutes and seconds.
Where possible, we respect how widgets are created in tkinter
using the methods **configure** and **cget** to define and access
own widget options. This will help to not write much code when adding
a widget to pygubu-designer.

Next, we create a module that will be responsible for register our
widget in pygubu and pygubu-designer.
The name of this module must be somehow unique to not collide
with standard widgets and those who come incorporated with pygubu.

The name chosen in this case is **customappwidgets.py**.

```
customapp /
  timewidget.py
  testapp.py
  customappwidgets.py
```
This module can be used to register more than one custom widget that we
have in our application.

The module code is as follows:

```python
from pygubu import BuilderObject, register_widget
from timewidget import TimeWidget


class TimeWidgetBuilder(BuilderObject):
    class_ = TimeWidget


register_widget('customappwidgets.timewidget', TimeWidgetBuilder,
                'TimeWidget', ('ttk', 'customapp'))

```

Inside the module, we define the class that will build our widget when
pygubu requires.
First we import two objects: BuilderObject and register_widget.

**BuilderObject** is the basis of all builders widget class and allows to describe
the characteristics of our widget (If it is a container, whether to accept
children, etc). In this case we only define the _class__ attribute, which
indicates to the builder the widget class it has to build.

**register_widget** is a function which as its name suggests allows
register our widget on pygubu.
Its definition is as follows:

`` `
def register_widget (classname, builder, label = None, tags = None):
`` `

**classname**: the unique name of our widget. By convention, we use
_buildermodule.widgetname_ to define our widget.
This attribute is one that is saved in the _.ui_ file generated.
This parameter is very important because pygubu use this to find
the module that will be responsible for register the builder class.

**builder**: the builder class, in our case TimeWidgetBuilder.

**label**: name displayed in the interface of pygubu-designer.

**tags**: are used to position the widget in the container widgets
of pygubu-designer. In this case we use `('ttk', 'customapp')`, "ttk" to
positioning in the branch "ttk" and "customapp" our sub-branch. If it were a
widget in which we use only tkinter classes, could be defined as
`('Tk', 'customapp')`.

After completing the definition of the module builder, just add it to the
preferences of pygubu-designer, in **Edit > Settings > Custom Widgets**.

![img1](img/incorporatecustomwidget-1.png)

After this, you must restart pygubu-designer so changes can be reflected
and see the new widget available for creating interfaces.

![img1](img/incorporatecustomwidget-2.png)

## Adding widget custom properties

TODO ... ;)

## Files

[timewidget.py](examples/customapp/timewidget.py)
[customappwidgets.py](examples/customapp/customappwidgets.py)
[testapp.py](examples/customapp/testapp.py)
[testapp.ui](examples/customapp/testapp.ui)
