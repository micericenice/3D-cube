# 3D cube

a spinning cube rendering tool developed in python to wireframe a 3D object in real time
<img width="494" height="844" alt="image" src="https://github.com/user-attachments/assets/d7e8f5d5-d523-4987-8169-0d1886968aaf" />


## features

- draws a 3D wireframe cube in the terminal in real time
- rotates the cube around the x, y, and z axes
- uses 3D perspective projection
- shades each character based on how far away it is
- change the rotation speed and direction
- move and zoom the camera
- pauses and restarts the animation
- shows a HUD with the current FPS and camera status
- change the display and animation settings
- uses a simple modular Python layout


## Controls

| key | controls |
|---|---|
| Q | quits the program |
| SPACE | pause or resume the animation |
| 1 / 2 / 3 | spin the cube faster on the X / Y / Z axis |
| 4 / 5 / 6 | spin the cube slower on the X / Y / Z axis |
| X / Y / Z | flip the spin direction on that axis |
| + / - | zoom in or out |
| [ / ] | move the camera closer or farther away |
| R | reset the rotation |
| C | reset the camera |


## requirements

- python 3.x
- windows (the program uses the `msvcrt` module to read key presses, so it only runs on Windows)

## installation

1. clone the repository:

   ```bash
   git clone https://github.com/micericenice/3D-cube.git
   cd 3D-cube
   ```

   create virtual environment:
    ```bash
   python -m venv .venv
   ```

   install the project:
   ```bash
   .\.venv\Scripts\python.exe -m pip install .
   ```

   

3. run the program:
   ```bash
   .\.venv\Scripts\terminal-cube.exe
   ```


## alt installation:
download `terminal-cube.exe` from the
[GitHub Releases](https://github.com/micericenice/3D-cube/releases).

run the program directly in your terminal
no python installation required

thats pretty much it
