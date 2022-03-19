# Contributing - Howto prepare the development environment

1. Clone the repository in your github account.

2. Prepare the environment in your computer.

```bash
# Open a **GitBash** console:
# Right click on Desktop (or the folder you want), Click open GitBash here.

# This is the python version installed here
$ python --version
Python 3.8.5

# Create a project folder
mkdir mypygubu-project
cd mypygubu-project

# Create a virtual environment called venv
python3 -m venv venv

# activate virtual environment
source ./venv/Scripts/activate

# clone pygubu repository (Or your own fork of pygubu repo)
git clone https://github.com/alejandroautalan/pygubu.git

# Change to pygubu folder, and install it in developer mode
cd pygubu
pip install -e ./

```
