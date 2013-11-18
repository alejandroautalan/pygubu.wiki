# Image property

Some tk widgets have an **image** property. In pygubu, this property accept an image file name that will be used when the widget is created.

## Using images in pygubu

To define a image, use the image selector located to the right of the property editor. The image name will be used as the 'key' for the selected image and saved into the ui file.

By default, the builder will search for images in the same directory of the specified ui file. Alternatively you can specify diferent resource folders using the method **add_resource_path(path)**. Those additional paths will be used to search for an image.

You must call **add_resource_path** before creating any widget that require your custom image.

In code you can retrieve a reference of the tkinter image using the method **get_image(name)**

The image types you can use will depend on the tk version installed.


### Example 1: Using image property

![img1](img/image_property_001.png)

Interface file: [image_property.ui](examples/image_property.ui)

Resource images: [green.gif](img/green.gif), [yellow.gif](img/yellow.gif), [red.gif](img/red.gif)

Full example code: [image_property.py](examples/image_property.py)


```python

    ...

    def _create_ui(self):
        #1: Create a builder
        self.builder = builder = pygubu.Builder()

        #2: Load an ui file
        builder.add_from_file('image_property.ui')

        #3: Set images path before creating any widget
        img_path = os.path.join(os.path.abspath(os.path.dirname(__file__)), '..', 'img')
        img_path = os.path.abspath(img_path)
        builder.add_resource_path(img_path)

        #4: Create the widget using self.master as parent
        self.mainwindow = builder.get_object('mainwindow', self.master)
    ...

```

