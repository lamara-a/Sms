[app]
title = SMS Dual SIM
package.name=smsdualsim
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy,pyjnius
orientation = portrait
fullscreen = 0

# Permissions Android nécessaires pour les fonctions demandées.
android.permissions = SEND_SMS,READ_SMS,RECEIVE_SMS,READ_CONTACTS,READ_PHONE_STATE
android.api = 35
android.minapi = 23
android.ndk = 27c
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
