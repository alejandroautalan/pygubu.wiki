# Control variable properties

These come in handy while designing via GUI builder. You can link "varival" to a slider widget as well as an entry widget. Then, without any work needed programmatically, when you move the slider using a mouse at run time, the "varival" number will change visibly in the entry widget as well. "varival" can be programmatically accessed in the python app code similar to this:
 
`print 'current value is '  , self.builder.tkvariables.__getitem__('varival').get()  `

will print different numbers when you pull the slider back and forth with the mouse, if you have followed the example code from this wiki. Note that those vars may not be initialized, they assume the designed values only after being manually operated once.

***

Some tk widgets have properties named **variable** or **textvarible**. Those properties contain **control variables**, objects that are used to control the value behind the widget. In pygubu, this property accepts a string identifier that will be used as the name of the variable when the widget is created.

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


