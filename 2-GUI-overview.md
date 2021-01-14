# Overview

The main interface is composed of the following sections:

![main interface](img/overview_01.png)


## Widgets Panel

This section shows the widgets available to use. It is divided in two main  branches, tk widgets and ttk widgets.

### Container widgets

These are the only widgets allowed to be inserted as root elements of the Widget Tree. You need to add one of this to continue adding widgets as children of the container widget.

### Control & Display widgets

These are the standard control widgets included in tk.

### Pygubu Helpers

These widgets are used to facilitate the creation of other widgets such as: Menuitems, Notebook Tabs, Panedwindow Panes, Treeview Columns, etc.


### Pygubu Widgets

These are custom widgets used to build the pygubu main window and are available to use.


## Widgets Tree

Shows the widgets included in the project as a tree hierarchy.

### Adding a widget

To add a widget to the tree, simply select the widget that will be the parent of the new widget and click the icon of the new widget on the Widgets Panel.

To add a new toplevel container, just make sure that no item is selected in the tree, and click on the container icon.

The columns displayed on the tree are the following:

**Widget Id**: the unique widget identifier.

**Class**: the widget class name.

**R**: Row number in which this widget is positioned in the parent grid.

**C**: Column number in which this widget is positioned in the parent grid.

In the top of the tree there is a search box. It can be used to search an specific widget identifier or class name.


## Widget Properties Editor

Allows to edit the properties of the current selected widget in the Widgets Tree.

It is divided in three sections:

**General**: shows the widget properties than can be edited.

**Layout**: allows to configure the layout of the widget. For now, the only layout supported is the grid method.

**Bindings**: allows to add new bindings to the widget.


## Preview Panel

Shows a preview of all toplevel widgets in the Widgets Tree.

Each toplevel widget is surrounded by a blue box and its unique identifier. You can drag the identifier to increase the size of the preview (this will depend on the layout configuration of the toplevel widget)

