import sys
import os

# Жолду автоматтык түрдө аныктоо
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Эми моделдерди импорттоо
try:
    from core import models
    print("Моделдер ийгиликтүү кошулду!")
except ModuleNotFoundError:
    print("Ката: 'core' папкасынын ичинде 'models.py' файлы бар экенин текшериңиз.")