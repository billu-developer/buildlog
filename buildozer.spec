[app]
title = BuildLog
package.name = buildlog
package.domain = org.mycompany.buildlog
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy==2.3.0,plyer,kivy_garden.graph,pyjnius
orientation = portrait
android.api = 33
android.minapi = 21
android.sdk = 33
android.ndk = 25b
android.permissions = POST_NOTIFICATIONS,VIBRATE
android.enable_androidx = True

[buildozer]
log_level = 2
warn_on_root = 1
