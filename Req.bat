@echo off
echo Installing Python packages...

REM Upgrade pip
python -m pip install --upgrade pip

REM Install packages
pip install numpy==1.25.2
pip install pygame
pip install opencv-python
pip install PyQt5
pip install wmi
pip install pycryptodomex
pip install pywin32
pip install psutil
pip install requests
pip install "matplotlib --prefer-binary"
pip install ultralytics
pip install pandas
pip install Pillow
pip install PyYAML
pip install scipy
pip install seaborn
pip install tqdm
pip install onnxruntime==1.15
pip install onnxruntime_gpu
pip install comtypes
pip install torch==2.3.1+cu118 -f https://download.pytorch.org/whl/torch_stable.html
pip install torchvision==0.18.1+cu118 -f https://download.pytorch.org/whl/torch_stable.html
pip install observable
pip install bettercam
pip install pyserial
pip install cryptography
pip install torch_tensorrt

echo All packages installed - ANY ERROR JOIN THE DISCORD - .gg/venzaud.
pause
