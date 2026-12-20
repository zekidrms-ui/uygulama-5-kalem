[app]

title = Zeki Kalem
package.name = zekikalem
# main.py içindeki Java sınıfı com.ornek.zekikalem.ScreenGrab olduğu için
# domain "com.ornek", paket adı "zekikalem" kalmalı.
package.domain = com.ornek

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,java
version = 26.27.01

requirements = python3==3.10.12,hostpython3==3.10.12,kivy,pyjnius,android

orientation = portrait
fullscreen = 0

icon.filename = %(source.dir)s/icon.png

# ---- Android ---------------------------------------------------------------
android.api = 34
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

# "Her yerde" katmanı + ekran görüntüsü + galeriye kayıt için izinler
android.permissions = SYSTEM_ALERT_WINDOW, FOREGROUND_SERVICE, FOREGROUND_SERVICE_MEDIA_PROJECTION, POST_NOTIFICATIONS, WRITE_EXTERNAL_STORAGE

# Java kaynakları: java/com/ornek/zekikalem/ScreenGrab.java ve CaptureService.java
android.add_src = java

# Ekran yakalama servisi <application> içine eklenir (manifest_extra.xml)
android.extra_manifest_application_xml = manifest_extra.xml

[buildozer]
log_level = 2
warn_on_root = 1
