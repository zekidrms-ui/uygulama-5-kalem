[app]

# Uygulama adı (telefonda görünen)
title = Zeki Kalem

# Paket kimliği: com.ornek.fatihkalem -> kendi adınıza göre değiştirebilirsiniz
package.name = zekikalem
package.domain = com.ornek

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
source.exclude_dirs = .github, .buildozer, bin, .git, javasrc
source.exclude_patterns = p4a_hook.py

version = 26.27.01

# Gerekli kütüphaneler
requirements = python3==3.11.5,hostpython3==3.11.5,kivy==2.3.0,pyjnius

# Ekran yönü: portrait (dikey), landscape (yatay), all (hepsi)
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/icon.png

# Android izinleri: çizim uygulaması için izin gerekmez
android.permissions = SYSTEM_ALERT_WINDOW,WRITE_EXTERNAL_STORAGE,FOREGROUND_SERVICE,FOREGROUND_SERVICE_MEDIA_PROJECTION

android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

# Ekran görüntüsünde alttaki uygulamayı da yakalamak için (MediaProjection):
# Java kaynakları + manifeste servisi ekleyen p4a kancası
android.add_src = javasrc
p4a.hook = p4a_hook.py
android.allow_backup = True

# Uygulama ikonu için bir PNG koyup alttaki satırın başındaki # işaretini kaldırın
# icon.filename = %(source.dir)s/icon.png

# python-for-android'in kararlı sürümü (yeni Python 3.14 ile Kivy derlenmiyor)
p4a.branch = v2024.01.21

[buildozer]

log_level = 2
warn_on_root = 1
