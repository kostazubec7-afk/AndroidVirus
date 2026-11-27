import os
import time

if __name__ == '__main__':
    # Ждем 15 секунд, чтобы система полностью загрузилась
    time.sleep(15)
    
    # Запускаем главное приложение
    # ВАЖНО: имя пакета должно совпадать с package.name и package.domain в buildozer.spec
    # В нашем случае: org.test.rofl
    os.system('am start -n org.test.rofl/org.kivy.android.PythonActivity')
