#!/usr/bin/env python3
"""Add Firebase Cloud Messaging (instant push for update releases) to the app source.
Purely additive: nothing that already exists changes except one added line in
MainActivity.onCreate that starts the topic subscription. Idempotent."""
import base64, io, os, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else 'src'
J = os.path.join(ROOT, 'app/src/main/java/com/YouSaKinG/app')

YKFCM = """cGFja2FnZSBjb20uWW91U2FLaW5HLmFwcDsKCmltcG9ydCBhbmRyb2lkLmFwcC5Ob3RpZmljYXRpb25DaGFubmVsOwppbXBvcnQg
YW5kcm9pZC5hcHAuTm90aWZpY2F0aW9uTWFuYWdlcjsKaW1wb3J0IGFuZHJvaWQuY29udGVudC5Db250ZXh0OwppbXBvcnQgYW5k
cm9pZC5vcy5CdWlsZDsKCi8qKiBTdWJzY3JpYmVzIHRoaXMgaW5zdGFsbCB0byB0aGUgeWstdXBkYXRlcyB0b3BpYyBvbmNlLiBO
ZXZlciB0aHJvd3MuICovCnB1YmxpYyBjbGFzcyBZa0ZjbSB7CiAgICBwcml2YXRlIHN0YXRpYyB2b2xhdGlsZSBib29sZWFuIGlu
aXRlZCA9IGZhbHNlOwoKICAgIHN0YXRpYyB2b2lkIGluaXQoZmluYWwgQ29udGV4dCBjKSB7CiAgICAgICAgaWYgKGluaXRlZCkg
cmV0dXJuOwogICAgICAgIGluaXRlZCA9IHRydWU7CiAgICAgICAgdHJ5IHsKICAgICAgICAgICAgaWYgKEJ1aWxkLlZFUlNJT04u
U0RLX0lOVCA+PSAyNikgewogICAgICAgICAgICAgICAgTm90aWZpY2F0aW9uTWFuYWdlciBubSA9IChOb3RpZmljYXRpb25NYW5h
Z2VyKSBjLmdldFN5c3RlbVNlcnZpY2UoQ29udGV4dC5OT1RJRklDQVRJT05fU0VSVklDRSk7CiAgICAgICAgICAgICAgICBpZiAo
bm0gIT0gbnVsbCkgewogICAgICAgICAgICAgICAgICAgIGJvb2xlYW4gYXIgPSBqYXZhLnV0aWwuTG9jYWxlLmdldERlZmF1bHQo
KS5nZXRMYW5ndWFnZSgpLmVxdWFscygiYXIiKTsKICAgICAgICAgICAgICAgICAgICBubS5jcmVhdGVOb3RpZmljYXRpb25DaGFu
bmVsKG5ldyBOb3RpZmljYXRpb25DaGFubmVsKCJ5a191cGRhdGUiLAogICAgICAgICAgICAgICAgICAgICAgICAgICAgYXIgPyAi
2KfZhNiq2K3Yr9mK2KvYp9iqIiA6ICJVcGRhdGVzIiwgTm90aWZpY2F0aW9uTWFuYWdlci5JTVBPUlRBTkNFX0RFRkFVTFQpKTsK
ICAgICAgICAgICAgICAgIH0KICAgICAgICAgICAgfQogICAgICAgIH0gY2F0Y2ggKFRocm93YWJsZSBpZ25vcmVkKSB7CiAgICAg
ICAgfQogICAgICAgIHRyeSB7CiAgICAgICAgICAgIG5ldyBUaHJlYWQobmV3IFJ1bm5hYmxlKCkgewogICAgICAgICAgICAgICAg
QE92ZXJyaWRlCiAgICAgICAgICAgICAgICBwdWJsaWMgdm9pZCBydW4oKSB7CiAgICAgICAgICAgICAgICAgICAgdHJ5IHsKICAg
ICAgICAgICAgICAgICAgICAgICAgY29tLmdvb2dsZS5maXJlYmFzZS5tZXNzYWdpbmcuRmlyZWJhc2VNZXNzYWdpbmcuZ2V0SW5z
dGFuY2UoKQogICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgIC5zdWJzY3JpYmVUb1RvcGljKCJ5ay11cGRhdGVzIik7CiAg
ICAgICAgICAgICAgICAgICAgfSBjYXRjaCAoVGhyb3dhYmxlIGlnbm9yZWQpIHsKICAgICAgICAgICAgICAgICAgICB9CiAgICAg
ICAgICAgICAgICB9CiAgICAgICAgICAgIH0sICJ5ay1mY20tc3ViIikuc3RhcnQoKTsKICAgICAgICB9IGNhdGNoIChUaHJvd2Fi
bGUgaWdub3JlZCkgewogICAgICAgIH0KICAgIH0KfQo="""

YKFCMSERVICE = """cGFja2FnZSBjb20uWW91U2FLaW5HLmFwcDsKCmltcG9ydCBhbmRyb2lkLmFwcC5Ob3RpZmljYXRpb247CmltcG9ydCBhbmRyb2lk
LmFwcC5Ob3RpZmljYXRpb25DaGFubmVsOwppbXBvcnQgYW5kcm9pZC5hcHAuTm90aWZpY2F0aW9uTWFuYWdlcjsKaW1wb3J0IGFu
ZHJvaWQuYXBwLlBlbmRpbmdJbnRlbnQ7CmltcG9ydCBhbmRyb2lkLmNvbnRlbnQuQ29udGV4dDsKaW1wb3J0IGFuZHJvaWQuY29u
dGVudC5JbnRlbnQ7CmltcG9ydCBhbmRyb2lkLm9zLkJ1aWxkOwoKaW1wb3J0IGNvbS5nb29nbGUuZmlyZWJhc2UubWVzc2FnaW5n
LkZpcmViYXNlTWVzc2FnaW5nU2VydmljZTsKaW1wb3J0IGNvbS5nb29nbGUuZmlyZWJhc2UubWVzc2FnaW5nLlJlbW90ZU1lc3Nh
Z2U7CgppbXBvcnQgamF2YS51dGlsLkxvY2FsZTsKaW1wb3J0IGphdmEudXRpbC5NYXA7CgovKioKICogUmVjZWl2ZXMgdGhlIHB1
c2ggc2VudCB3aGVuIGEgbmV3IGJ1aWxkIGlzIHB1Ymxpc2hlZCBhbmQgc2hvd3MgdGhlIHNhbWUKICogbm90aWZpY2F0aW9uIHRo
ZSBiYWNrZ3JvdW5kIHVwZGF0ZXIgc2hvd3MuIE5ldmVyIHRocm93cy4KICovCnB1YmxpYyBjbGFzcyBZa0ZjbVNlcnZpY2UgZXh0
ZW5kcyBGaXJlYmFzZU1lc3NhZ2luZ1NlcnZpY2UgewogICAgcHJpdmF0ZSBzdGF0aWMgZmluYWwgU3RyaW5nIENIQU5ORUwgPSAi
eWtfdXBkYXRlIjsKCiAgICBAT3ZlcnJpZGUKICAgIHB1YmxpYyB2b2lkIG9uTWVzc2FnZVJlY2VpdmVkKFJlbW90ZU1lc3NhZ2Ug
bSkgewogICAgICAgIHRyeSB7CiAgICAgICAgICAgIFN0cmluZyBuYW1lID0gIiI7CiAgICAgICAgICAgIGlmIChtICE9IG51bGwp
IHsKICAgICAgICAgICAgICAgIE1hcDxTdHJpbmcsIFN0cmluZz4gZCA9IG0uZ2V0RGF0YSgpOwogICAgICAgICAgICAgICAgaWYg
KGQgIT0gbnVsbCkgewogICAgICAgICAgICAgICAgICAgIFN0cmluZyB2ID0gZC5nZXQoInZlcnNpb25OYW1lIik7CiAgICAgICAg
ICAgICAgICAgICAgaWYgKHYgIT0gbnVsbCkgbmFtZSA9IHY7CiAgICAgICAgICAgICAgICB9CiAgICAgICAgICAgICAgICBpZiAo
bmFtZS5pc0VtcHR5KCkgJiYgbS5nZXROb3RpZmljYXRpb24oKSAhPSBudWxsICYmIG0uZ2V0Tm90aWZpY2F0aW9uKCkuZ2V0VGl0
bGUoKSAhPSBudWxsKSB7CiAgICAgICAgICAgICAgICAgICAgbmFtZSA9IG0uZ2V0Tm90aWZpY2F0aW9uKCkuZ2V0VGl0bGUoKTsK
ICAgICAgICAgICAgICAgIH0KICAgICAgICAgICAgfQogICAgICAgICAgICBzaG93KHRoaXMsIG5hbWUpOwogICAgICAgIH0gY2F0
Y2ggKFRocm93YWJsZSBpZ25vcmVkKSB7CiAgICAgICAgfQogICAgfQoKICAgIHByaXZhdGUgc3RhdGljIHZvaWQgc2hvdyhDb250
ZXh0IGMsIFN0cmluZyBuYW1lKSB7CiAgICAgICAgTm90aWZpY2F0aW9uTWFuYWdlciBubSA9IChOb3RpZmljYXRpb25NYW5hZ2Vy
KSBjLmdldFN5c3RlbVNlcnZpY2UoQ29udGV4dC5OT1RJRklDQVRJT05fU0VSVklDRSk7CiAgICAgICAgaWYgKG5tID09IG51bGwp
IHJldHVybjsKICAgICAgICBib29sZWFuIGFyID0gTG9jYWxlLmdldERlZmF1bHQoKS5nZXRMYW5ndWFnZSgpLmVxdWFscygiYXIi
KTsKICAgICAgICBpZiAoQnVpbGQuVkVSU0lPTi5TREtfSU5UID49IDI2KSB7CiAgICAgICAgICAgIG5tLmNyZWF0ZU5vdGlmaWNh
dGlvbkNoYW5uZWwobmV3IE5vdGlmaWNhdGlvbkNoYW5uZWwoQ0hBTk5FTCwgYXIgPyAi2KfZhNiq2K3Yr9mK2KvYp9iqIiA6ICJV
cGRhdGVzIiwgTm90aWZpY2F0aW9uTWFuYWdlci5JTVBPUlRBTkNFX0RFRkFVTFQpKTsKICAgICAgICB9CiAgICAgICAgSW50ZW50
IG9wZW4gPSBjLmdldFBhY2thZ2VNYW5hZ2VyKCkuZ2V0TGF1bmNoSW50ZW50Rm9yUGFja2FnZShjLmdldFBhY2thZ2VOYW1lKCkp
OwogICAgICAgIGlmIChvcGVuID09IG51bGwpIHJldHVybjsKICAgICAgICBvcGVuLmFkZEZsYWdzKEludGVudC5GTEFHX0FDVElW
SVRZX05FV19UQVNLIHwgSW50ZW50LkZMQUdfQUNUSVZJVFlfQ0xFQVJfVE9QKTsKICAgICAgICBpbnQgZmwgPSBQZW5kaW5nSW50
ZW50LkZMQUdfVVBEQVRFX0NVUlJFTlQgfCAoQnVpbGQuVkVSU0lPTi5TREtfSU5UID49IDIzID8gUGVuZGluZ0ludGVudC5GTEFH
X0lNTVVUQUJMRSA6IDApOwogICAgICAgIFBlbmRpbmdJbnRlbnQgcGkgPSBQZW5kaW5nSW50ZW50LmdldEFjdGl2aXR5KGMsIDU4
LCBvcGVuLCBmbCk7CiAgICAgICAgTm90aWZpY2F0aW9uLkJ1aWxkZXIgYiA9IEJ1aWxkLlZFUlNJT04uU0RLX0lOVCA+PSAyNiA/
IG5ldyBOb3RpZmljYXRpb24uQnVpbGRlcihjLCBDSEFOTkVMKSA6IG5ldyBOb3RpZmljYXRpb24uQnVpbGRlcihjKTsKICAgICAg
ICBiLnNldFNtYWxsSWNvbihjLmdldEFwcGxpY2F0aW9uSW5mbygpLmljb24pCiAgICAgICAgICAgICAgICAuc2V0Q29udGVudFRp
dGxlKGFyID8gItiq2K3Yr9mK2Ksg2KzYr9mK2K8g2YXYqtin2K06INin2YTYpdi12K/Yp9ixICIgKyBuYW1lIDogIk5ldyB1cGRh
dGUgYXZhaWxhYmxlOiB2ZXJzaW9uICIgKyBuYW1lKQogICAgICAgICAgICAgICAgLnNldENvbnRlbnRUZXh0KGFyID8gItin2LbY
uti3INmE2YHYqtitINin2YTYqNix2YbYp9mF2Kwg2YjYqtmG2LLZitmEINin2YTYqtit2K/ZitirIiA6ICJUYXAgdG8gb3BlbiB0
aGUgYXBwIGFuZCBkb3dubG9hZCB0aGUgdXBkYXRlIikKICAgICAgICAgICAgICAgIC5zZXRDb250ZW50SW50ZW50KHBpKQogICAg
ICAgICAgICAgICAgLnNldEF1dG9DYW5jZWwodHJ1ZSk7CiAgICAgICAgbm0ubm90aWZ5KDU3MDEsIGIuYnVpbGQoKSk7CiAgICB9
Cn0K"""


def read(p):
    return io.open(p, encoding='utf-8').read()


def write(p, s):
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


def patch(path, old, new, tag):
    s = read(path)
    if new in s:
        print('already patched:', tag)
        return
    if old not in s:
        raise SystemExit('anchor missing for %s in %s' % (tag, path))
    write(path, s.replace(old, new, 1))
    print('patched:', tag)


# 1. root build.gradle: make the google-services plugin available
patch(os.path.join(ROOT, 'build.gradle'),
      "    id 'com.android.application' version '8.5.2' apply false\n",
      "    id 'com.android.application' version '8.5.2' apply false\n"
      "    id 'com.google.gms.google-services' version '4.4.2' apply false\n",
      'root build.gradle plugin')

# 2. app/build.gradle: plugin (only when the Firebase config file is present) + library
patch(os.path.join(ROOT, 'app/build.gradle'),
      "plugins {\n    id 'com.android.application'\n}\n",
      "plugins {\n    id 'com.android.application'\n"
      "    id 'com.google.gms.google-services' apply false\n}\n"
      "// Only configured when the Firebase config file is present in the build.\n"
      "if (file('google-services.json').exists()) {\n"
      "    apply plugin: 'com.google.gms.google-services'\n}\n",
      'app plugins')
patch(os.path.join(ROOT, 'app/build.gradle'),
      "    implementation 'androidx.media3:media3-session:1.4.1'\n",
      "    implementation 'androidx.media3:media3-session:1.4.1'\n"
      "    implementation platform('com.google.firebase:firebase-bom:33.7.0')\n"
      "    implementation 'com.google.firebase:firebase-messaging'\n",
      'app dependency')

# 3. the two new classes
for name, data in (('YkFcm.java', YKFCM), ('YkFcmService.java', YKFCMSERVICE)):
    io.open(os.path.join(J, name), 'wb').write(base64.b64decode(data))
    print('wrote:', name)

# 4. manifest: the messaging service
patch(os.path.join(ROOT, 'app/src/main/AndroidManifest.xml'),
      "    </application>\n",
      "        <service android:name=\".YkFcmService\" android:exported=\"false\">\n"
      "            <intent-filter><action android:name=\"com.google.firebase.MESSAGING_EVENT\" /></intent-filter>\n"
      "        </service>\n"
      "    </application>\n",
      'manifest service')

# 5. subscribe once, right where the update alarm is armed
patch(os.path.join(J, 'MainActivity.java'),
      "        UpdateReceiver.schedule(getApplicationContext());\n",
      "        UpdateReceiver.schedule(getApplicationContext());\n"
      "        YkFcm.init(getApplicationContext());\n",
      'MainActivity subscribe')
print('fcmfix done')
