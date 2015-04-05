import os
import pygubu


FILE_PATH = os.path.dirname(os.path.abspath(__file__))
UI = os.path.join(FILE_PATH, 'testapp.ui')


class MyApplication(object):

    def __init__(self, master):
        builder = pygubu.Builder()
        builder.add_from_file(UI)
        self.mainwindow = builder.get_object('mainwindow')

    def run(self):
        self.mainwindow.mainloop()


if __name__ == '__main__':
    app = MyApplication(None)
    app.run()
