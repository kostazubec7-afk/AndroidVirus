[app]
title = RansomPrank
package.name = rofl
package.domain = org.test

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,wav

# Разрешения (файлы и автозапуск)
android.permissions = WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE, RECEIVE_BOOT_COMPLETED, FOREGROUND_SERVICE, WAKE_LOCK

# Подключаем сервис для автозапуска
android.services = myservice:service.py:foreground:sticky:broadcast=android.intent.action.BOOT_COMPLETED

version = 1.0
requirements = python3,kivy
orientation = portrait
fullscreen = 1
android.accept_sdk_license = True
# Android API
android.api = 33
android.minapi = 24

# NDK — используем тот, что уже есть в системе, и не качаем свой
android.ndk = 27b
android.ndk_api = 24

# Отключаем скачивание NDK (важно!)
android.ndk_path = /usr/local/lib/android/sdk/ndk/27.3.13750724
