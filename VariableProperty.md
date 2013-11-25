# Control variable properties

Some tk widgets have properties named **variable** or **textvarible**. Those properties contain **control variables**, objects that are used to control the value behind the widget. In pygubu, this property accept an string identifier that will be used as the name of the variable when the widget is created.

## Using control variables in pygubu

To define a variable just put the name of the variable in the property editor. By default, the variable created will be a tkinter **StringVar**. To specify a diferent type you can use the combobox.

The available types are StringVar, IntVar, DoubleVar, BooleanVar. See the tk documentation for knowing how a widget manages each type.

In code you can retrieve a reference of the tkinter variable using the builder method **get_variable(name)**


### Example 1: Using control variable properties

![img1](img/controlvariables_001.png)

![img1](img/controlvariables_002.png)

![img1](img/controlvariables_003.png)

![img1](img/controlvariables_004.png)

Interface file: [controlvariables.ui](examples/controlvariables.ui)

Full example code: [controlvariables.py](examples/controlvariables.py)


