To apply padding to only one side of a widget in Pygubu Designer, separate the values of both sides with a space.

## **padx**

For example, if you have: padx **50** in Pygubu, it will apply a padx of 50 to both sides (left and right).
![padx50](https://user-images.githubusercontent.com/45316730/130280163-3b3ddd1a-70ad-463a-876e-2b932f21c48b.png)


***


If you want to apply the value only to the left side of the widget and not the right, change padx to **50 0**
![padx_right](https://user-images.githubusercontent.com/45316730/130280309-6d8fb25a-ec5a-44f7-bfff-93a85c4c45c7.png)

***


Similarly if you want to apply the padding to the right side of the widget, but not the left, change padx to **0 50**
![padx_left](https://user-images.githubusercontent.com/45316730/130280503-54af8d1f-e991-4181-82f8-bb830b4fa8ea.png)


This applies to both pack and grid and the same technique can be used for pady as well.

## **pady**

If you have: pady 50 in Pygubu, it will apply the padding to both the top and the bottom of the widget.

![pady_both](https://user-images.githubusercontent.com/45316730/130281018-9f001c8b-3e10-4e02-a40a-52c1d54f2a82.png)

***


If you want to apply pady 50 to the top only, set pady to **50 0**

![pady_top](https://user-images.githubusercontent.com/45316730/130280787-b05e7cd6-8e1c-4a1e-aafb-549442fed4ea.png)

***

If you want to apply pady 50 to the bottom only, set pady **0 50**

![pady_bottom](https://user-images.githubusercontent.com/45316730/130281231-97ce2c91-dd4d-4e78-99ac-365922125fc4.png)


## **Different padding on each side**

The value of zero (0) means you don't want to set a value for that side, but you could specify a different value for each side.

For example, if you wanted the right side to have more spacing than the left:
padx **20 40**

![padx_diff](https://user-images.githubusercontent.com/45316730/130281340-2d7b837c-c21c-48c1-ab52-eac81f3f96b1.png)


That will give the left side of the widget a padx of **20** and the right side of the widget a padx of **40**.