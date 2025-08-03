# QR Code Demonstration Program

## Packages
### Installing
```
pip install segno
pip install opencv-python
```

### Creating QR Codes
We're using a Python package called Segno to create QR codes. Here are some
links:
* [Segno on Pypi](https://pypi.org/project/segno/)
* [Segno Documentation](https://segno.readthedocs.io/en/latest/)
* [Real Python Tutorial on Generating QR Codes](https://realpython.com/python-generate-qr-code/)

### Reading QR Codes
We're using a tool called OpenCV to access the webcam and read QR codes. OpenCV,
which stands for *Open Source Computer Vision Library* is a set of tools for
real-time computer vision operations. OpenCV was originally developed by Intel
and it's been around since 1999. It was written in C++ but there is a Python
wrapper package called *opencv-python*. (There are also wrappers for Java,
Javascript, and Matlab). Here are some links for learning about OpenCV:
* [opencv-python on PyPi](https://pypi.org/project/opencv-python/)
* [OPenCV Python Tutorials](https://docs.opencv.org/4.x/d6/d00/tutorial_py_root.html)


## Running the Program
### Creating a QR Code
In Powershell or Terminal, in the same file that contains main.py:
```
python main.py create "text-to-embed-in-QR-code" filename.png
```

### Reading a QR Code
```
python main.py read
```
Press the Q key to quit the program.

## Understanding How the Program Works
See the comments and docstrings in [main.py](main.py)
