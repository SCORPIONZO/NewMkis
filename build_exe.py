import os
import subprocess
import sys
from pathlib import Path

def build_executable():
    """
    Скрипт для упаковки Python-приложения в автономный исполняемый файл с помощью PyInstaller
    """
    print("Начинаем процесс упаковки приложения...")
    
    # Устанавливаем зависимости проекта, если они не установлены
    print("Проверяем зависимости...")
    try:
        import PyQt6
        import cv2
        import numpy as np
        import onvif
        import zeep
    except ImportError as e:
        print(f"Устанавливаем зависимости... Ошибка: {e}")
        subprocess.check_call([sys.executable, "install_requirements.py"])
    
    # Запускаем PyInstaller с файлом спецификации
    print("Запускаем PyInstaller...")
    try:
        result = subprocess.run([
            sys.executable, 
            "-m", 
            "PyInstaller", 
            "oncam_app.spec"
        ], check=True, capture_output=True, text=True)
        
        print("Выходной код:", result.returncode)
        print("STDOUT:", result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
        
        print("Приложение успешно упаковано!")
        print("Исполняемый файл находится в папке 'dist' проекта")
        
    except subprocess.CalledProcessError as e:
        print(f"Ошибка при выполнении PyInstaller: {e}")
        print(f"STDERR: {e.stderr}")
        return False
    except FileNotFoundError:
        print("PyInstaller не установлен. Устанавливаем...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("PyInstaller установлен, повторяем сборку...")
        build_executable()
    
    return True

def build_simple():
    """
    Упрощенная сборка с минимальными настройками
    """
    print("Начинаем упрощенную сборку приложения...")
    
    # Проверяем зависимости
    try:
        import PyQt6
        import cv2
        import numpy as np
        import onvif
        import zeep
    except ImportError as e:
        print(f"Устанавливаем зависимости... Ошибка: {e}")
        subprocess.check_call([sys.executable, "install_requirements.py"])
    
    print("Запускаем упрощенную сборку PyInstaller...")
    try:
        # Простая команда PyInstaller с добавлением всех необходимых библиотек
        cmd = [
            sys.executable,
            "-m", 
            "PyInstaller",
            "--onefile",
            "--windowed",  # Без консоли
            "--add-data", "translations;translations",  # Добавляем папку переводов
            "--hidden-import=cv2",
            "--hidden-import=cv2.data",
            "--hidden-import=numpy",
            "--hidden-import=onvif",
            "--hidden-import=onvif.wsdl",
            "--hidden-import=onvif.wsp",
            "--hidden-import=onvif.schema",
            "--hidden-import=onvif.services",
            "--hidden-import=zeep",
            "--hidden-import=zeep.proxy",
            "--hidden-import=zeep.wsdl",
            "--hidden-import=zeep.transports",
            "--hidden-import=zeep.cache",
            "--hidden-import=zeep.helpers",
            "--hidden-import=xml",
            "--hidden-import=xml.etree",
            "--hidden-import=xml.etree.ElementTree",
            "--hidden-import=lxml",
            "--hidden-import=lxml.etree",
            "--hidden-import=lxml.html",
            "--hidden-import=lxml.isoschematron",
            "--collect-data", "onvif",
            "--collect-data", "zeep",
            "standalone_app.py"
        ]
        
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        
        print("Выходной код:", result.returncode)
        print("STDOUT:", result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
        
        print("Приложение успешно упаковано (упрощенным способом)!")
        print("Исполняемый файл находится в папке 'dist' проекта")
        
    except subprocess.CalledProcessError as e:
        print(f"Ошибка при выполнении упрощенной сборки PyInstaller: {e}")
        print(f"STDERR: {e.stderr}")
        return False
    except FileNotFoundError:
        print("PyInstaller не установлен. Устанавливаем...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("PyInstaller установлен, повторяем сборку...")
        build_simple()
    
    return True

def build_with_debug():
    """
    Сборка с отладочной консолью для диагностики проблем
    """
    print("Начинаем сборку приложения с отладочной консолью...")
    
    # Проверяем зависимости
    try:
        import PyQt6
        import cv2
        import numpy as np
        import onvif
        import zeep
    except ImportError as e:
        print(f"Устанавливаем зависимости... Ошибка: {e}")
        subprocess.check_call([sys.executable, "install_requirements.py"])
    
    print("Запускаем сборку PyInstaller с консолью...")
    try:
        # Сборка с консольным окном для диагностики
        cmd = [
            sys.executable,
            "-m", 
            "PyInstaller",
            "--onefile",
            "--console",  # Включаем консоль для диагностики
            "--add-data", "translations;translations",
            "--hidden-import=cv2",
            "--hidden-import=cv2.data",
            "--hidden-import=numpy",
            "--hidden-import=onvif",
            "--hidden-import=onvif.wsdl",
            "--hidden-import=onvif.wsp",
            "--hidden-import=onvif.schema",
            "--hidden-import=onvif.services",
            "--hidden-import=zeep",
            "--hidden-import=zeep.proxy",
            "--hidden-import=zeep.wsdl",
            "--hidden-import=zeep.transports",
            "--hidden-import=zeep.cache",
            "--hidden-import=zeep.helpers",
            "--hidden-import=xml",
            "--hidden-import=xml.etree",
            "--hidden-import=xml.etree.ElementTree",
            "--hidden-import=lxml",
            "--hidden-import=lxml.etree",
            "--hidden-import=lxml.html",
            "--hidden-import=lxml.isoschematron",
            "--collect-data", "onvif",
            "--collect-data", "zeep",
            "standalone_app.py"
        ]
        
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        
        print("Выходной код:", result.returncode)
        print("STDOUT:", result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
        
        print("Приложение успешно упаковано (с консолью для диагностики)!")
        print("Исполняемый файл находится в папке 'dist' проекта")
        
    except subprocess.CalledProcessError as e:
        print(f"Ошибка при выполнении сборки PyInstaller с консолью: {e}")
        print(f"STDERR: {e.stderr}")
        return False
    except FileNotFoundError:
        print("PyInstaller не установлен. Устанавливаем...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("PyInstaller установлен, повторяем сборку...")
        build_with_debug()
    
    return True

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "--simple":
            build_simple()
        elif sys.argv[1] == "--debug":
            build_with_debug()
        else:
            build_executable()
    else:
        build_executable()