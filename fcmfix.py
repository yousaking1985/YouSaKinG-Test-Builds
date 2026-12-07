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

YKFCMSERVICE = """cGFja2FnZSBjb20uWW91U2FLaW5HLmFwcDsKCmltcG9ydCBhbmRyb2lkLmFwcC5Ob3RpZmljYXRpb247CmltcG9ydCBhbmRy
b2lkLmFwcC5Ob3RpZmljYXRpb25DaGFubmVsOwppbXBvcnQgYW5kcm9pZC5hcHAuTm90aWZpY2F0aW9uTWFuYWdlcjsKaW1w
b3J0IGFuZHJvaWQuYXBwLlBlbmRpbmdJbnRlbnQ7CmltcG9ydCBhbmRyb2lkLmNvbnRlbnQuQ29udGV4dDsKaW1wb3J0IGFu
ZHJvaWQuY29udGVudC5JbnRlbnQ7CmltcG9ydCBhbmRyb2lkLmNvbnRlbnQuU2hhcmVkUHJlZmVyZW5jZXM7CmltcG9ydCBh
bmRyb2lkLmNvbnRlbnQucG0uUGFja2FnZUluZm87CmltcG9ydCBhbmRyb2lkLm9zLkJ1aWxkOwoKaW1wb3J0IGNvbS5nb29n
bGUuZmlyZWJhc2UubWVzc2FnaW5nLkZpcmViYXNlTWVzc2FnaW5nU2VydmljZTsKaW1wb3J0IGNvbS5nb29nbGUuZmlyZWJh
c2UubWVzc2FnaW5nLlJlbW90ZU1lc3NhZ2U7CgppbXBvcnQgamF2YS51dGlsLkxvY2FsZTsKaW1wb3J0IGphdmEudXRpbC5N
YXA7CgovKioKICogUmVjZWl2ZXMgdGhlIHB1c2ggc2VudCB3aGVuIGEgbmV3IGJ1aWxkIGlzIHB1Ymxpc2hlZCBhbmQgc2hv
d3MgdGhlIHNhbWUKICogbm90aWZpY2F0aW9uIHRoZSBiYWNrZ3JvdW5kIHVwZGF0ZXIgc2hvd3MuIE5ldmVyIHRocm93cy4K
ICogdjI6IHdoZW4gdGhpcyBpbnN0YWxsIGlzIGFscmVhZHkgb24gdGhlIHB1c2hlZCB2ZXJzaW9uIChvciBuZXdlcikgbm90
aGluZyBpcyBzaG93bjsKICogdGhlIHZlcnNpb24gaXMgcmVtZW1iZXJlZCBzbyB0aGUgYmFja2dyb3VuZCBjaGVjayBzdGF5
cyBxdWlldCB0b28uCiAqLwpwdWJsaWMgY2xhc3MgWWtGY21TZXJ2aWNlIGV4dGVuZHMgRmlyZWJhc2VNZXNzYWdpbmdTZXJ2
aWNlIHsKICAgIHByaXZhdGUgc3RhdGljIGZpbmFsIFN0cmluZyBDSEFOTkVMID0gInlrX3VwZGF0ZSI7CiAgICBwcml2YXRl
IHN0YXRpYyBmaW5hbCBTdHJpbmcgUFJFRlMgPSAieWtfdXBkIjsKCiAgICBAT3ZlcnJpZGUKICAgIHB1YmxpYyB2b2lkIG9u
TWVzc2FnZVJlY2VpdmVkKFJlbW90ZU1lc3NhZ2UgbSkgewogICAgICAgIHRyeSB7CiAgICAgICAgICAgIFN0cmluZyBuYW1l
ID0gIiI7CiAgICAgICAgICAgIGxvbmcgY29kZSA9IDA7CiAgICAgICAgICAgIGlmIChtICE9IG51bGwpIHsKICAgICAgICAg
ICAgICAgIE1hcDxTdHJpbmcsIFN0cmluZz4gZCA9IG0uZ2V0RGF0YSgpOwogICAgICAgICAgICAgICAgaWYgKGQgIT0gbnVs
bCkgewogICAgICAgICAgICAgICAgICAgIFN0cmluZyB2ID0gZC5nZXQoInZlcnNpb25OYW1lIik7CiAgICAgICAgICAgICAg
ICAgICAgaWYgKHYgIT0gbnVsbCkgbmFtZSA9IHY7CiAgICAgICAgICAgICAgICAgICAgU3RyaW5nIGN2ID0gZC5nZXQoInZl
cnNpb25Db2RlIik7CiAgICAgICAgICAgICAgICAgICAgaWYgKGN2ICE9IG51bGwpIHsKICAgICAgICAgICAgICAgICAgICAg
ICAgdHJ5IHsgY29kZSA9IExvbmcucGFyc2VMb25nKGN2LnRyaW0oKSk7IH0gY2F0Y2ggKFRocm93YWJsZSBpZ25vcmVkKSB7
IH0KICAgICAgICAgICAgICAgICAgICB9CiAgICAgICAgICAgICAgICB9CiAgICAgICAgICAgICAgICBpZiAobmFtZS5pc0Vt
cHR5KCkgJiYgbS5nZXROb3RpZmljYXRpb24oKSAhPSBudWxsICYmIG0uZ2V0Tm90aWZpY2F0aW9uKCkuZ2V0VGl0bGUoKSAh
PSBudWxsKSB7CiAgICAgICAgICAgICAgICAgICAgbmFtZSA9IG0uZ2V0Tm90aWZpY2F0aW9uKCkuZ2V0VGl0bGUoKTsKICAg
ICAgICAgICAgICAgIH0KICAgICAgICAgICAgfQogICAgICAgICAgICBzaG93KHRoaXMsIG5hbWUsIGNvZGUpOwogICAgICAg
IH0gY2F0Y2ggKFRocm93YWJsZSBpZ25vcmVkKSB7CiAgICAgICAgfQogICAgfQoKICAgIHByaXZhdGUgc3RhdGljIGxvbmcg
aW5zdGFsbGVkQ29kZShDb250ZXh0IGMpIHsKICAgICAgICB0cnkgewogICAgICAgICAgICBQYWNrYWdlSW5mbyBwaSA9IGMu
Z2V0UGFja2FnZU1hbmFnZXIoKS5nZXRQYWNrYWdlSW5mbyhjLmdldFBhY2thZ2VOYW1lKCksIDApOwogICAgICAgICAgICBy
ZXR1cm4gQnVpbGQuVkVSU0lPTi5TREtfSU5UID49IDI4ID8gcGkuZ2V0TG9uZ1ZlcnNpb25Db2RlKCkgOiBwaS52ZXJzaW9u
Q29kZTsKICAgICAgICB9IGNhdGNoIChUaHJvd2FibGUgdCkgewogICAgICAgICAgICByZXR1cm4gMDsKICAgICAgICB9CiAg
ICB9CgogICAgcHJpdmF0ZSBzdGF0aWMgU3RyaW5nIGluc3RhbGxlZE5hbWUoQ29udGV4dCBjKSB7CiAgICAgICAgdHJ5IHsK
ICAgICAgICAgICAgUGFja2FnZUluZm8gcGkgPSBjLmdldFBhY2thZ2VNYW5hZ2VyKCkuZ2V0UGFja2FnZUluZm8oYy5nZXRQ
YWNrYWdlTmFtZSgpLCAwKTsKICAgICAgICAgICAgcmV0dXJuIHBpLnZlcnNpb25OYW1lID09IG51bGwgPyAiIiA6IHBpLnZl
cnNpb25OYW1lOwogICAgICAgIH0gY2F0Y2ggKFRocm93YWJsZSB0KSB7CiAgICAgICAgICAgIHJldHVybiAiIjsKICAgICAg
ICB9CiAgICB9CgogICAgLyoqIFJlbWVtYmVyIHRoZSB2ZXJzaW9uIHRoaXMgcHVzaCB3YXMgYWJvdXQsIHNvIHRoZSBiYWNr
Z3JvdW5kIGNoZWNrIGRvZXMgbm90IHJlcGVhdCBpdC4gKi8KICAgIHByaXZhdGUgc3RhdGljIHZvaWQgcmVtZW1iZXIoQ29u
dGV4dCBjLCBsb25nIGNvZGUpIHsKICAgICAgICB0cnkgewogICAgICAgICAgICBpZiAoY29kZSA8PSAwKSByZXR1cm47CiAg
ICAgICAgICAgIFNoYXJlZFByZWZlcmVuY2VzIHNwID0gYy5nZXRTaGFyZWRQcmVmZXJlbmNlcyhQUkVGUywgQ29udGV4dC5N
T0RFX1BSSVZBVEUpOwogICAgICAgICAgICBpZiAoc3AuZ2V0TG9uZygibm90aWZpZWQiLCAwKSA8IGNvZGUpIHNwLmVkaXQo
KS5wdXRMb25nKCJub3RpZmllZCIsIGNvZGUpLmFwcGx5KCk7CiAgICAgICAgfSBjYXRjaCAoVGhyb3dhYmxlIGlnbm9yZWQp
IHsKICAgICAgICB9CiAgICB9CgogICAgcHJpdmF0ZSBzdGF0aWMgdm9pZCBzaG93KENvbnRleHQgYywgU3RyaW5nIG5hbWUs
IGxvbmcgY29kZSkgewogICAgICAgIC8vIGFscmVhZHkgb24gdGhpcyBidWlsZCAob3IgbmV3ZXIpOiBzaG93IG5vdGhpbmcs
IG9ubHkgcmVtZW1iZXIgaXQKICAgICAgICBsb25nIGN1ciA9IGluc3RhbGxlZENvZGUoYyk7CiAgICAgICAgYm9vbGVhbiB1
cFRvRGF0ZSA9IGNvZGUgPiAwID8gKGNvZGUgPD0gY3VyKSA6ICghbmFtZS5pc0VtcHR5KCkgJiYgbmFtZS5lcXVhbHMoaW5z
dGFsbGVkTmFtZShjKSkpOwogICAgICAgIGlmICh1cFRvRGF0ZSkgewogICAgICAgICAgICByZW1lbWJlcihjLCBjb2RlKTsK
ICAgICAgICAgICAgcmV0dXJuOwogICAgICAgIH0KICAgICAgICBOb3RpZmljYXRpb25NYW5hZ2VyIG5tID0gKE5vdGlmaWNh
dGlvbk1hbmFnZXIpIGMuZ2V0U3lzdGVtU2VydmljZShDb250ZXh0Lk5PVElGSUNBVElPTl9TRVJWSUNFKTsKICAgICAgICBp
ZiAobm0gPT0gbnVsbCkgcmV0dXJuOwogICAgICAgIGJvb2xlYW4gYXIgPSBMb2NhbGUuZ2V0RGVmYXVsdCgpLmdldExhbmd1
YWdlKCkuZXF1YWxzKCJhciIpOwogICAgICAgIGlmIChCdWlsZC5WRVJTSU9OLlNES19JTlQgPj0gMjYpIHsKICAgICAgICAg
ICAgbm0uY3JlYXRlTm90aWZpY2F0aW9uQ2hhbm5lbChuZXcgTm90aWZpY2F0aW9uQ2hhbm5lbChDSEFOTkVMLCBhciA/ICLY
p9mE2KrYrdiv2YrYq9in2KoiIDogIlVwZGF0ZXMiLCBOb3RpZmljYXRpb25NYW5hZ2VyLklNUE9SVEFOQ0VfREVGQVVMVCkp
OwogICAgICAgIH0KICAgICAgICBJbnRlbnQgb3BlbiA9IGMuZ2V0UGFja2FnZU1hbmFnZXIoKS5nZXRMYXVuY2hJbnRlbnRG
b3JQYWNrYWdlKGMuZ2V0UGFja2FnZU5hbWUoKSk7CiAgICAgICAgaWYgKG9wZW4gPT0gbnVsbCkgcmV0dXJuOwogICAgICAg
IG9wZW4uYWRkRmxhZ3MoSW50ZW50LkZMQUdfQUNUSVZJVFlfTkVXX1RBU0sgfCBJbnRlbnQuRkxBR19BQ1RJVklUWV9DTEVB
Ul9UT1ApOwogICAgICAgIGludCBmbCA9IFBlbmRpbmdJbnRlbnQuRkxBR19VUERBVEVfQ1VSUkVOVCB8IChCdWlsZC5WRVJT
SU9OLlNES19JTlQgPj0gMjMgPyBQZW5kaW5nSW50ZW50LkZMQUdfSU1NVVRBQkxFIDogMCk7CiAgICAgICAgUGVuZGluZ0lu
dGVudCBwaSA9IFBlbmRpbmdJbnRlbnQuZ2V0QWN0aXZpdHkoYywgNTgsIG9wZW4sIGZsKTsKICAgICAgICBOb3RpZmljYXRp
b24uQnVpbGRlciBiID0gQnVpbGQuVkVSU0lPTi5TREtfSU5UID49IDI2ID8gbmV3IE5vdGlmaWNhdGlvbi5CdWlsZGVyKGMs
IENIQU5ORUwpIDogbmV3IE5vdGlmaWNhdGlvbi5CdWlsZGVyKGMpOwogICAgICAgIGIuc2V0U21hbGxJY29uKGMuZ2V0QXBw
bGljYXRpb25JbmZvKCkuaWNvbikKICAgICAgICAgICAgICAgIC5zZXRDb250ZW50VGl0bGUoYXIgPyAi2KrYrdiv2YrYqyDY
rNiv2YrYryDZhdiq2KfYrTog2KfZhNil2LXYr9in2LEgIiArIG5hbWUgOiAiTmV3IHVwZGF0ZSBhdmFpbGFibGU6IHZlcnNp
b24gIiArIG5hbWUpCiAgICAgICAgICAgICAgICAuc2V0Q29udGVudFRleHQoYXIgPyAi2KfYtti62Lcg2YTZgdiq2K0g2KfZ
hNio2LHZhtin2YXYrCDZiNiq2YbYstmK2YQg2KfZhNiq2K3Yr9mK2KsiIDogIlRhcCB0byBvcGVuIHRoZSBhcHAgYW5kIGRv
d25sb2FkIHRoZSB1cGRhdGUiKQogICAgICAgICAgICAgICAgLnNldENvbnRlbnRJbnRlbnQocGkpCiAgICAgICAgICAgICAg
ICAuc2V0QXV0b0NhbmNlbCh0cnVlKTsKICAgICAgICBubS5ub3RpZnkoNTcwMSwgYi5idWlsZCgpKTsKICAgICAgICByZW1l
bWJlcihjLCBjb2RlKTsKICAgIH0KfQo="""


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
