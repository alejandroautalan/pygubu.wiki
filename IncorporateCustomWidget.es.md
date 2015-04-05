# Como incorporar un widget propio (desde la version 0.9.7.3)

Supongamos que tenemos un widget propio que queremos incorporar a
pygubu-builder. Nuestro widget se llama TimeWidget y vive en el
modulo timewidget.py. Este a su vez es parte de nuestra aplicacion
llamada customapp, y su modulo principal es testapp.py.

La estrucutra de directorios es la siguiente:

```
customapp/
  timewidget.py
  testapp.py
```

En primera instancia haremos que pygubu-designer reconozca nuestro widget
y pueda ser utilizado para crear interfaces, sin tener en cuenta las
opciones especificas del widget.

El codigo de TimeWidget puede verse aqui. Es una clase que deriva de ttk.Frame
y que permite ingresar horas, minutos, y segundos.
En lo posible, respetamos la forma en que los widgets de tkinter estan creados
usando las funciones **configure** y **cget** para definir y acceder a las
opciones propias del widget. Esto ayudara a no escribir tanto codigo para
incorporar el widget a pygubu-designer.

A continuacion creamos un modulo que sera el encargado de registrar nuestro
widget en pygubu y pygubu-designer.
El nombre de este modulo debe ser de alguna manera único para no colisionar
con los widgets standard y los que vienen incorporados con pygubu.

El nombre elegido en este caso será **customappwidgets.py**.

```
customapp/
  timewidget.py
  testapp.py
  customappwidgets.py
```

Este modulo puede ser usado para registrar mas de un custom widget que
tengamos en nuestra aplicación.

El codigo del modulo será el siguiente:

```python
from pygubu import BuilderObject, register_widget
from timewidget import TimeWidget


class TimeWidgetBuilder(BuilderObject):
    class_ = TimeWidget


register_widget('customappwidgets.timewidget', TimeWidgetBuilder,
                'TimeWidget', ('ttk', 'customapp'))

```

Dentro del modulo, definiremos la clase que construirá nuestro widget cuando
pygubu lo requiera.
En primer lugar importamos dos objetos: BuilderObject y register_widget.

**BuilderObject** es la clase base de todos los widget builders y permite describir
las características de nuestro widget (Si es un container, si acepta
hijos, etc). En este caso solo definimos el attributo _class__, que le indica
al builder la clase del widget que tiene que construir.

**register_widget** es una funcion que como su nombre lo indica permite
registrar nuestro widget en pygubu.
Su definición es la siguiente:

```
def register_widget(classname, builder, label=None, tags=None):
```

**classname**: es el nombre unico de nuestro widget. Por convención,
utilizaremos _modulobuilder.nombrewidget_ para definir a nuestro widget.
Este atributo es el que se guarda en el archivo _.ui_ generado.
Es muy importante este parametro ya que pygubu utiliza esto para encontrar
el modulo que será el encargado de registrar el builder.

**builder**: la clase constructora, en nuestro caso TimeWidgetBuilder.

**label**: nombre que se mostrará en la interface de pygubu-designer.

**tags**: se utilizan para posicionar el widget en el contenedor de widgets
de pygubu-designer. En este caso usamos `('ttk', 'customapp')`, "ttk" para
posicionarlo en la rama "ttk" y "customapp" nuestra sub-rama. Si fuera un
widget en el cual usamos solo clases de tkinter podríamos definirlo como
`('tk', 'customapp')`.

Una vez finalizado la definición del modulo builder, solo queda agregarlo
en las preferencias de pygubu-designer,
en **Editar->Preferencias->Custom Widgets**.

Luego de esto, es necesario reiniciar pygubu-designer para que podamos
ver el nuevo widget disponible para crear interfaces.

## Agregando las propiedades especfíficas del widget

TODO :|

## Files

[timewidget.py](examples/customapp/timewidget.py)
[customappwidgets.py](examples/customapp/customappwidgets.py)
[testapp.py](examples/customapp/testapp.py)
[testapp.ui](examples/customapp/testapp.ui)
