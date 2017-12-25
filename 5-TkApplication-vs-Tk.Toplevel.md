In pygubu, there are 2 schemes how to manually write the python app code, which then uses the *.ui file.

Most examples are of the **TkApplication** variety. Beginners should start there. There will be errors when the two varieties are not being kept apart. **You must decide at the beginning whether you want TkApplication or Tk.Toplevel** and be cautious when copy / pasting code from apps meant for the other type; i.e. there is some incompatibility in pygubu concerning this.



TkApplication is a helper class created before the tk.Toplevel widget
was added to pygubu.
It purpose was to facilitate the configuration of the default tk.Tk() root window, when the only
root widget available in pygubu was a Frame widget.

Since the class Tk.Toplevel was added, it is no longer necessary to use the helper class, because what the helper allowed, has already incorporated this class.
In other words **it is not intended to use both classes at the same time**.

When changing sticky property of Frames, don't forget to specify which columns and rows will be resizable using the weight property of them.

To specify initial window size using a tk.Toplevel widget, use the geometry property.