# Control variable properties

These come in handy while designing via GUI builder. You can link a "tkvariable" to a slider or entry widget. When you move the slider using a mouse at run-time, the "tkvariable" changes it value. It will change visibly in the entry widget, and your Python code can access it as follows:
 
`print('current value is '  , self.builder.get_variable('tkvariable_name').get())  `

Will print different numbers when you pull the slider back and forth with the mouse if you have followed the example code from this wiki. These variables will be uninitialized until the program user first operates the control.

***

Some tkinter widgets have properties named **variable** or **textvarible**. Those properties contain **control variables**, objects used to control the value behind the widget. This property accepts a string identifier used as the variable's name when creating a widget.

## Using control variables in pygubu

To define a variable, just put the variable's name in the property editor. By default, the variable created will be a tkinter **StringVar**. To specify a different type, you can use the combobox.

The available types are StringVar, IntVar, DoubleVar, BooleanVar. See the tkinter documentation for knowing how a widget manages each type.

In code, you can retrieve a reference of the tkinter variable using the builder method **get_variable(name)**


### Example 1: Using control variable properties

![img1](img/controlvariables_001.png)

![img1](img/controlvariables_002.png)

![img1](img/controlvariables_003.png)

![img1](img/controlvariables_004.png)

Interface file: [controlvariables.ui](examples/controlvariables.ui)

Full example code: [controlvariables.py](examples/controlvariables.py)


