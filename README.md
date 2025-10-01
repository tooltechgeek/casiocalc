# A minimal "ebook reader" for the CASIO fx-9750GIII

## What does it do?
The program loads a long text, which is split into pages that are displayed on the screen, the user can advance a page, go back one page or exit.

## How does it do it?
Not very elegantly. The textbook is stored in a python module that contains just the text in a variable.
The reader program loads the text by importing that module. 
(i.e. the book name is hard coded into the reader code, so to change books one must edit the reader program)
  
 
## How to upload to the calculator and read an example ebook 

1. Plug in the calculator to a computer using the USB cable.
2. Choose F1 (USB Flash) mode to enable USB drive
3. Copy the viewer.py and scifi.py files to the root folder of the calculator file system
4. Eject/unmount the USB drive safely
5. On the calculator choose Menu > Python
6. Select viewer.py
7. Press F1 (Run) - This will open the ebook 
8. To advance page press 'EXE'
9. To go back one page press '-' and exe (minus and then EXE)
10. To exit the ebook press '0' and exe. (number zero and EXE)

## How to create an ebook and update the reader to read the book

1. Open the example file 'scifi.py'
2. Replace the text with your text. Use only ASCII characters. (This is easier done in a  computer)
3. Save as a python file but with a new name, for example 'myfile.py'. Must be 8 characters or shorter.
4. Edit viewer.py to change the following lines:
```
      import scifi
```
   and
```
      lines = split_lines(scifi.text)
```
   instead of 'scifi' use 'myfile' on those lines
   
6. If the edits were done in a computer, then follow steps 1-4 above on how to upload files to the calculator.

 
