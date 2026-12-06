# updfix.py: make the background update check actually reach the phone, plus a Test-only
# "tap the version 5 times" notification test.
# 1) UpdateReceiver: one-shot RTC_WAKEUP alarm via setAndAllowWhileIdle, re-armed after every run;
#    lastCheck/lastResult/lastError in SharedPreferences "yk_upd"; "notified" written only after the
#    notification really reached the shade (permission + channel checked first); testNotify() helper.
# 2) MainActivity: onResume re-arms the alarm and checks at most every 5 minutes; a JS bridge method
#    testNotify() and a hook that runs only when the package id ends with .test (tap #ver five times).
import base64, io, sys

RECEIVER = """
cGFja2FnZSBjb20uWW91U2FLaW5HLmFwcDsKCmltcG9ydCBhbmRyb2lkLmFwcC5BbGFybU1hbmFnZXI7CmltcG9ydCBhbmRyb2lk
LmFwcC5Ob3RpZmljYXRpb247CmltcG9ydCBhbmRyb2lkLmFwcC5Ob3RpZmljYXRpb25DaGFubmVsOwppbXBvcnQgYW5kcm9pZC5h
cHAuTm90aWZpY2F0aW9uTWFuYWdlcjsKaW1wb3J0IGFuZHJvaWQuYXBwLlBlbmRpbmdJbnRlbnQ7CmltcG9ydCBhbmRyb2lkLmNv
bnRlbnQuQnJvYWRjYXN0UmVjZWl2ZXI7CmltcG9ydCBhbmRyb2lkLmNvbnRlbnQuQ29udGV4dDsKaW1wb3J0IGFuZHJvaWQuY29u
dGVudC5JbnRlbnQ7CmltcG9ydCBhbmRyb2lkLmNvbnRlbnQuU2hhcmVkUHJlZmVyZW5jZXM7CmltcG9ydCBhbmRyb2lkLmNvbnRl
bnQucG0uUGFja2FnZUluZm87CmltcG9ydCBhbmRyb2lkLm9zLkJ1aWxkOwoKaW1wb3J0IG9yZy5qc29uLkpTT05PYmplY3Q7Cgpp
bXBvcnQgamF2YS5pby5CeXRlQXJyYXlPdXRwdXRTdHJlYW07CmltcG9ydCBqYXZhLmlvLklucHV0U3RyZWFtOwppbXBvcnQgamF2
YS5uZXQuSHR0cFVSTENvbm5lY3Rpb247CmltcG9ydCBqYXZhLm5ldC5VUkw7CmltcG9ydCBqYXZhLnV0aWwuTG9jYWxlOwoKLyoq
CiAqIEJhY2tncm91bmQgY2hlY2sgb2YgdGhlIHZlcnNpb24gZmlsZSBldmVyeSAxNSBtaW51dGVzLiBQb3N0cyBhIGxvY2FsIG5v
dGlmaWNhdGlvbiB3aGVuIGEgbmV3ZXIgYnVpbGQgZXhpc3RzLgogKgogKiB2MiAod2FrZXVwKTogdGhlIGNoZWNrIGlzIGFybWVk
IGFzIGEgb25lLXNob3QgUlRDX1dBS0VVUCBhbGFybSB3aXRoIHNldEFuZEFsbG93V2hpbGVJZGxlLCBhbmQgdGhlCiAqIHJlY2Vp
dmVyIHJlLWFybXMgaXRzZWxmIGFmdGVyIGV2ZXJ5IHJ1bi4gQSByZXBlYXRpbmcgUlRDIChub24td2FrZXVwKSBhbGFybSBpcyBk
ZWZlcnJlZCB3aGlsZSB0aGUKICogcGhvbmUgaXMgaW4gRG96ZSwgd2hpY2ggaXMgd2h5IGEgbmV3IHJlbGVhc2UgY291bGQgc2l0
IHVubm90aWNlZCBmb3IgaG91cnMuCiAqLwpwdWJsaWMgY2xhc3MgVXBkYXRlUmVjZWl2ZXIgZXh0ZW5kcyBCcm9hZGNhc3RSZWNl
aXZlciB7CiAgICBwcml2YXRlIHN0YXRpYyBmaW5hbCBTdHJpbmcgQUNUSU9OID0gImNvbS5Zb3VTYUtpbkcuYXBwLlVQREFURV9D
SEVDSyI7CiAgICBwcml2YXRlIHN0YXRpYyBmaW5hbCBTdHJpbmcgQ0hBTk5FTCA9ICJ5a191cGRhdGUiOwogICAgcHJpdmF0ZSBz
dGF0aWMgZmluYWwgbG9uZyBFVkVSWSA9IDE1TCAqIDYwICogMTAwMDsKICAgIHByaXZhdGUgc3RhdGljIGZpbmFsIGxvbmcgRklS
U1QgPSA1TCAqIDYwICogMTAwMDsKICAgIHByaXZhdGUgc3RhdGljIGZpbmFsIFN0cmluZyBQUkVGUyA9ICJ5a191cGQiOwoKICAg
IC8qKiBBcm0gdGhlIG5leHQgY2hlY2suIFNhZmUgdG8gY2FsbCBvbiBldmVyeSBhcHAgc3RhcnQsIG9uIGJvb3QgYW5kIGFmdGVy
IGFuIGluc3RhbGwuICovCiAgICBzdGF0aWMgdm9pZCBzY2hlZHVsZShDb250ZXh0IGMpIHsKICAgICAgICBzY2hlZHVsZShjLCBG
SVJTVCk7CiAgICB9CgogICAgc3RhdGljIHZvaWQgc2NoZWR1bGUoQ29udGV4dCBjLCBsb25nIGRlbGF5TXMpIHsKICAgICAgICB0
cnkgewogICAgICAgICAgICBBbGFybU1hbmFnZXIgYW0gPSAoQWxhcm1NYW5hZ2VyKSBjLmdldFN5c3RlbVNlcnZpY2UoQ29udGV4
dC5BTEFSTV9TRVJWSUNFKTsKICAgICAgICAgICAgaWYgKGFtID09IG51bGwpIHJldHVybjsKICAgICAgICAgICAgSW50ZW50IGkg
PSBuZXcgSW50ZW50KGMsIFVwZGF0ZVJlY2VpdmVyLmNsYXNzKS5zZXRBY3Rpb24oQUNUSU9OKTsKICAgICAgICAgICAgaW50IGZs
ID0gUGVuZGluZ0ludGVudC5GTEFHX1VQREFURV9DVVJSRU5UIHwgKEJ1aWxkLlZFUlNJT04uU0RLX0lOVCA+PSAyMyA/IFBlbmRp
bmdJbnRlbnQuRkxBR19JTU1VVEFCTEUgOiAwKTsKICAgICAgICAgICAgUGVuZGluZ0ludGVudCBwaSA9IFBlbmRpbmdJbnRlbnQu
Z2V0QnJvYWRjYXN0KGMsIDU3LCBpLCBmbCk7CiAgICAgICAgICAgIGxvbmcgYXQgPSBTeXN0ZW0uY3VycmVudFRpbWVNaWxsaXMo
KSArIE1hdGgubWF4KDYwTCAqIDEwMDAsIGRlbGF5TXMpOwogICAgICAgICAgICBpZiAoQnVpbGQuVkVSU0lPTi5TREtfSU5UID49
IDIzKSB7CiAgICAgICAgICAgICAgICAvLyBmaXJlcyBpbiBEb3plIHRvbywgYW5kIHdha2VzIHRoZSBkZXZpY2UKICAgICAgICAg
ICAgICAgIGFtLnNldEFuZEFsbG93V2hpbGVJZGxlKEFsYXJtTWFuYWdlci5SVENfV0FLRVVQLCBhdCwgcGkpOwogICAgICAgICAg
ICB9IGVsc2UgewogICAgICAgICAgICAgICAgYW0uc2V0KEFsYXJtTWFuYWdlci5SVENfV0FLRVVQLCBhdCwgcGkpOwogICAgICAg
ICAgICB9CiAgICAgICAgfSBjYXRjaCAoVGhyb3dhYmxlIGlnbm9yZWQpIHsKICAgICAgICB9CiAgICB9CgogICAgQE92ZXJyaWRl
CiAgICBwdWJsaWMgdm9pZCBvblJlY2VpdmUoZmluYWwgQ29udGV4dCBjdHgsIEludGVudCBpbnRlbnQpIHsKICAgICAgICBTdHJp
bmcgYSA9IGludGVudCA9PSBudWxsID8gbnVsbCA6IGludGVudC5nZXRBY3Rpb24oKTsKICAgICAgICBpZiAoSW50ZW50LkFDVElP
Tl9CT09UX0NPTVBMRVRFRC5lcXVhbHMoYSkgfHwgSW50ZW50LkFDVElPTl9NWV9QQUNLQUdFX1JFUExBQ0VELmVxdWFscyhhKSkg
ewogICAgICAgICAgICBzY2hlZHVsZShjdHgpOwogICAgICAgICAgICByZXR1cm47CiAgICAgICAgfQogICAgICAgIGZpbmFsIFBl
bmRpbmdSZXN1bHQgcHIgPSBnb0FzeW5jKCk7CiAgICAgICAgbmV3IFRocmVhZCgoKSAtPiB7CiAgICAgICAgICAgIHRyeSB7CiAg
ICAgICAgICAgICAgICBjaGVjayhjdHguZ2V0QXBwbGljYXRpb25Db250ZXh0KCkpOwogICAgICAgICAgICB9IGNhdGNoIChUaHJv
d2FibGUgaWdub3JlZCkgewogICAgICAgICAgICB9IGZpbmFsbHkgewogICAgICAgICAgICAgICAgLy8gb25lLXNob3QgYWxhcm06
IGFsd2F5cyBhcm0gdGhlIG5leHQgb25lLCBldmVuIHdoZW4gdGhlIGNoZWNrIGZhaWxlZAogICAgICAgICAgICAgICAgdHJ5IHsg
c2NoZWR1bGUoY3R4LmdldEFwcGxpY2F0aW9uQ29udGV4dCgpKTsgfSBjYXRjaCAoVGhyb3dhYmxlIGlnbm9yZWQpIHsgfQogICAg
ICAgICAgICAgICAgcHIuZmluaXNoKCk7CiAgICAgICAgICAgIH0KICAgICAgICB9KS5zdGFydCgpOwogICAgfQoKICAgIEBTdXBw
cmVzc1dhcm5pbmdzKCJkZXByZWNhdGlvbiIpCiAgICBwcml2YXRlIHN0YXRpYyBsb25nIGN1cnJlbnRDb2RlKENvbnRleHQgYykg
dGhyb3dzIEV4Y2VwdGlvbiB7CiAgICAgICAgUGFja2FnZUluZm8gcGkgPSBjLmdldFBhY2thZ2VNYW5hZ2VyKCkuZ2V0UGFja2Fn
ZUluZm8oYy5nZXRQYWNrYWdlTmFtZSgpLCAwKTsKICAgICAgICByZXR1cm4gQnVpbGQuVkVSU0lPTi5TREtfSU5UID49IDI4ID8g
cGkuZ2V0TG9uZ1ZlcnNpb25Db2RlKCkgOiBwaS52ZXJzaW9uQ29kZTsKICAgIH0KCiAgICBwcml2YXRlIHN0YXRpYyB2b2lkIG5v
dGUoQ29udGV4dCBjLCBTdHJpbmcgcmVzdWx0LCBTdHJpbmcgZXJyb3IpIHsKICAgICAgICB0cnkgewogICAgICAgICAgICBTaGFy
ZWRQcmVmZXJlbmNlcyBzcCA9IGMuZ2V0U2hhcmVkUHJlZmVyZW5jZXMoUFJFRlMsIENvbnRleHQuTU9ERV9QUklWQVRFKTsKICAg
ICAgICAgICAgU2hhcmVkUHJlZmVyZW5jZXMuRWRpdG9yIGUgPSBzcC5lZGl0KCkucHV0TG9uZygibGFzdENoZWNrIiwgU3lzdGVt
LmN1cnJlbnRUaW1lTWlsbGlzKCkpLnB1dFN0cmluZygibGFzdFJlc3VsdCIsIHJlc3VsdCk7CiAgICAgICAgICAgIGlmIChlcnJv
ciA9PSBudWxsKSBlLnJlbW92ZSgibGFzdEVycm9yIik7IGVsc2UgZS5wdXRTdHJpbmcoImxhc3RFcnJvciIsIGVycm9yLmxlbmd0
aCgpID4gMTgwID8gZXJyb3Iuc3Vic3RyaW5nKDAsIDE4MCkgOiBlcnJvcik7CiAgICAgICAgICAgIGUuYXBwbHkoKTsKICAgICAg
ICB9IGNhdGNoIChUaHJvd2FibGUgaWdub3JlZCkgewogICAgICAgIH0KICAgIH0KCiAgICBwcml2YXRlIHN0YXRpYyB2b2lkIGNo
ZWNrKENvbnRleHQgYykgewogICAgICAgIEh0dHBVUkxDb25uZWN0aW9uIGggPSBudWxsOwogICAgICAgIHRyeSB7CiAgICAgICAg
ICAgIGggPSAoSHR0cFVSTENvbm5lY3Rpb24pIG5ldyBVUkwoVXBkYXRlTWFuYWdlci5iYXNlICsgImxhdGVzdC9kb3dubG9hZC92
ZXJzaW9uLmpzb24iKS5vcGVuQ29ubmVjdGlvbigpOwogICAgICAgICAgICBoLnNldENvbm5lY3RUaW1lb3V0KDE1MDAwKTsKICAg
ICAgICAgICAgaC5zZXRSZWFkVGltZW91dCgzMDAwMCk7CiAgICAgICAgICAgIGguc2V0SW5zdGFuY2VGb2xsb3dSZWRpcmVjdHMo
dHJ1ZSk7CiAgICAgICAgICAgIGguc2V0UmVxdWVzdFByb3BlcnR5KCJVc2VyLUFnZW50IiwgIllvdVNhS2luRy1VcGRhdGVyIik7
CiAgICAgICAgICAgIGludCBjb2RlID0gaC5nZXRSZXNwb25zZUNvZGUoKTsKICAgICAgICAgICAgaWYgKGNvZGUgIT0gMjAwKSB7
CiAgICAgICAgICAgICAgICBub3RlKGMsICJodHRwIiwgIkhUVFAgIiArIGNvZGUpOwogICAgICAgICAgICAgICAgcmV0dXJuOwog
ICAgICAgICAgICB9CiAgICAgICAgICAgIElucHV0U3RyZWFtIGluID0gaC5nZXRJbnB1dFN0cmVhbSgpOwogICAgICAgICAgICBC
eXRlQXJyYXlPdXRwdXRTdHJlYW0gYm8gPSBuZXcgQnl0ZUFycmF5T3V0cHV0U3RyZWFtKCk7CiAgICAgICAgICAgIGJ5dGVbXSBi
dWYgPSBuZXcgYnl0ZVs0MDk2XTsKICAgICAgICAgICAgaW50IG47CiAgICAgICAgICAgIHdoaWxlICgobiA9IGluLnJlYWQoYnVm
KSkgPiAwKSB7CiAgICAgICAgICAgICAgICBiby53cml0ZShidWYsIDAsIG4pOwogICAgICAgICAgICAgICAgaWYgKGJvLnNpemUo
KSA+IDIwMDAwKSB7CiAgICAgICAgICAgICAgICAgICAgbm90ZShjLCAiZXJyb3IiLCAidmVyc2lvbi5qc29uIHRvbyBsYXJnZSIp
OwogICAgICAgICAgICAgICAgICAgIHJldHVybjsKICAgICAgICAgICAgICAgIH0KICAgICAgICAgICAgfQogICAgICAgICAgICBK
U09OT2JqZWN0IG8gPSBuZXcgSlNPTk9iamVjdChiby50b1N0cmluZygiVVRGLTgiKSk7CiAgICAgICAgICAgIGxvbmcgdmMgPSBv
Lm9wdExvbmcoInZlcnNpb25Db2RlIiwgMCk7CiAgICAgICAgICAgIGlmICh2YyA8PSBjdXJyZW50Q29kZShjKSkgewogICAgICAg
ICAgICAgICAgbm90ZShjLCAibGF0ZXN0IiwgbnVsbCk7CiAgICAgICAgICAgICAgICByZXR1cm47CiAgICAgICAgICAgIH0KICAg
ICAgICAgICAgU2hhcmVkUHJlZmVyZW5jZXMgc3AgPSBjLmdldFNoYXJlZFByZWZlcmVuY2VzKFBSRUZTLCBDb250ZXh0Lk1PREVf
UFJJVkFURSk7CiAgICAgICAgICAgIGlmIChzcC5nZXRMb25nKCJub3RpZmllZCIsIDApID49IHZjKSB7CiAgICAgICAgICAgICAg
ICBub3RlKGMsICJhbHJlYWR5LW5vdGlmaWVkIiwgbnVsbCk7CiAgICAgICAgICAgICAgICByZXR1cm47CiAgICAgICAgICAgIH0K
ICAgICAgICAgICAgU3RyaW5nIG5hbWUgPSBvLm9wdFN0cmluZygidmVyc2lvbk5hbWUiLCBTdHJpbmcudmFsdWVPZih2YykpOwog
ICAgICAgICAgICBTdHJpbmcgd2h5ID0gbm90aWZ5VXNlcihjLCBuYW1lLCBmYWxzZSk7CiAgICAgICAgICAgIGlmICh3aHkgPT0g
bnVsbCkgewogICAgICAgICAgICAgICAgLy8gb25seSByZW1lbWJlciBpdCBvbmNlIHRoZSBub3RpZmljYXRpb24gcmVhbGx5IHJl
YWNoZWQgdGhlIHNoYWRlCiAgICAgICAgICAgICAgICBzcC5lZGl0KCkucHV0TG9uZygibm90aWZpZWQiLCB2YykuYXBwbHkoKTsK
ICAgICAgICAgICAgICAgIG5vdGUoYywgIm5vdGlmaWVkIiwgbnVsbCk7CiAgICAgICAgICAgIH0gZWxzZSB7CiAgICAgICAgICAg
ICAgICBub3RlKGMsICJibG9ja2VkIiwgd2h5KTsKICAgICAgICAgICAgfQogICAgICAgIH0gY2F0Y2ggKFRocm93YWJsZSB0KSB7
CiAgICAgICAgICAgIG5vdGUoYywgImVycm9yIiwgdC5nZXRDbGFzcygpLmdldFNpbXBsZU5hbWUoKSArICI6ICIgKyB0LmdldE1l
c3NhZ2UoKSk7CiAgICAgICAgfSBmaW5hbGx5IHsKICAgICAgICAgICAgaWYgKGggIT0gbnVsbCkgewogICAgICAgICAgICAgICAg
dHJ5IHsgaC5kaXNjb25uZWN0KCk7IH0gY2F0Y2ggKFRocm93YWJsZSBpZ25vcmVkKSB7IH0KICAgICAgICAgICAgfQogICAgICAg
IH0KICAgIH0KCiAgICAvKiogVGVzdCBidWlsZHMgb25seTogcG9zdCBhIG5vdGlmaWNhdGlvbiByaWdodCBub3cuIE51bGwgd2hl
biBwb3N0ZWQsIG90aGVyd2lzZSB0aGUgcmVhc29uLiAqLwogICAgc3RhdGljIFN0cmluZyB0ZXN0Tm90aWZ5KENvbnRleHQgYykg
ewogICAgICAgIHJldHVybiBub3RpZnlVc2VyKGMsICJ0ZXN0IiwgdHJ1ZSk7CiAgICB9CgogICAgLyoqIFJldHVybnMgbnVsbCB3
aGVuIHRoZSBub3RpZmljYXRpb24gd2FzIHBvc3RlZCwgb3IgYSBzaG9ydCByZWFzb24gd2hlbiBpdCBjb3VsZCBub3QgYmUuICov
CiAgICBzdGF0aWMgU3RyaW5nIG5vdGlmeVVzZXIoQ29udGV4dCBjLCBTdHJpbmcgbmFtZSwgYm9vbGVhbiB0ZXN0KSB7CiAgICAg
ICAgdHJ5IHsKICAgICAgICAgICAgTm90aWZpY2F0aW9uTWFuYWdlciBubSA9IChOb3RpZmljYXRpb25NYW5hZ2VyKSBjLmdldFN5
c3RlbVNlcnZpY2UoQ29udGV4dC5OT1RJRklDQVRJT05fU0VSVklDRSk7CiAgICAgICAgICAgIGlmIChubSA9PSBudWxsKSByZXR1
cm4gIm5vIE5vdGlmaWNhdGlvbk1hbmFnZXIiOwogICAgICAgICAgICBpZiAoQnVpbGQuVkVSU0lPTi5TREtfSU5UID49IDMzCiAg
ICAgICAgICAgICAgICAgICAgJiYgYy5jaGVja1NlbGZQZXJtaXNzaW9uKCJhbmRyb2lkLnBlcm1pc3Npb24uUE9TVF9OT1RJRklD
QVRJT05TIikgIT0gYW5kcm9pZC5jb250ZW50LnBtLlBhY2thZ2VNYW5hZ2VyLlBFUk1JU1NJT05fR1JBTlRFRCkgewogICAgICAg
ICAgICAgICAgcmV0dXJuICJwZXJtaXNzaW9uIGRlbmllZCI7CiAgICAgICAgICAgIH0KICAgICAgICAgICAgaWYgKEJ1aWxkLlZF
UlNJT04uU0RLX0lOVCA+PSAyNCAmJiAhbm0uYXJlTm90aWZpY2F0aW9uc0VuYWJsZWQoKSkgcmV0dXJuICJub3RpZmljYXRpb25z
IG9mZiI7CiAgICAgICAgICAgIGJvb2xlYW4gYXIgPSBMb2NhbGUuZ2V0RGVmYXVsdCgpLmdldExhbmd1YWdlKCkuZXF1YWxzKCJh
ciIpOwogICAgICAgICAgICBpZiAoQnVpbGQuVkVSU0lPTi5TREtfSU5UID49IDI2KSB7CiAgICAgICAgICAgICAgICBOb3RpZmlj
YXRpb25DaGFubmVsIGNoID0gbm0uZ2V0Tm90aWZpY2F0aW9uQ2hhbm5lbChDSEFOTkVMKTsKICAgICAgICAgICAgICAgIGlmIChj
aCA9PSBudWxsKSB7CiAgICAgICAgICAgICAgICAgICAgbm0uY3JlYXRlTm90aWZpY2F0aW9uQ2hhbm5lbChuZXcgTm90aWZpY2F0
aW9uQ2hhbm5lbChDSEFOTkVMLCBhciA/ICLYp9mE2KrYrdiv2YrYq9in2KoiIDogIlVwZGF0ZXMiLCBOb3RpZmljYXRpb25NYW5h
Z2VyLklNUE9SVEFOQ0VfREVGQVVMVCkpOwogICAgICAgICAgICAgICAgfSBlbHNlIGlmIChjaC5nZXRJbXBvcnRhbmNlKCkgPT0g
Tm90aWZpY2F0aW9uTWFuYWdlci5JTVBPUlRBTkNFX05PTkUpIHsKICAgICAgICAgICAgICAgICAgICByZXR1cm4gImNoYW5uZWwg
YmxvY2tlZCI7CiAgICAgICAgICAgICAgICB9CiAgICAgICAgICAgIH0KICAgICAgICAgICAgSW50ZW50IG9wZW4gPSBjLmdldFBh
Y2thZ2VNYW5hZ2VyKCkuZ2V0TGF1bmNoSW50ZW50Rm9yUGFja2FnZShjLmdldFBhY2thZ2VOYW1lKCkpOwogICAgICAgICAgICBp
ZiAob3BlbiA9PSBudWxsKSByZXR1cm4gIm5vIGxhdW5jaCBpbnRlbnQiOwogICAgICAgICAgICBvcGVuLmFkZEZsYWdzKEludGVu
dC5GTEFHX0FDVElWSVRZX05FV19UQVNLIHwgSW50ZW50LkZMQUdfQUNUSVZJVFlfQ0xFQVJfVE9QKTsKICAgICAgICAgICAgaW50
IGZsID0gUGVuZGluZ0ludGVudC5GTEFHX1VQREFURV9DVVJSRU5UIHwgKEJ1aWxkLlZFUlNJT04uU0RLX0lOVCA+PSAyMyA/IFBl
bmRpbmdJbnRlbnQuRkxBR19JTU1VVEFCTEUgOiAwKTsKICAgICAgICAgICAgUGVuZGluZ0ludGVudCBwaSA9IFBlbmRpbmdJbnRl
bnQuZ2V0QWN0aXZpdHkoYywgNTgsIG9wZW4sIGZsKTsKICAgICAgICAgICAgTm90aWZpY2F0aW9uLkJ1aWxkZXIgYiA9IEJ1aWxk
LlZFUlNJT04uU0RLX0lOVCA+PSAyNiA/IG5ldyBOb3RpZmljYXRpb24uQnVpbGRlcihjLCBDSEFOTkVMKSA6IG5ldyBOb3RpZmlj
YXRpb24uQnVpbGRlcihjKTsKICAgICAgICAgICAgU3RyaW5nIHRpdGxlID0gdGVzdAogICAgICAgICAgICAgICAgICAgID8gKGFy
ID8gItil2LTYudin2LEg2KrYrNix2YrYqNmKINmF2YYgWW91U2FLaW5HIiA6ICJUZXN0IG5vdGlmaWNhdGlvbiBmcm9tIFlvdVNh
S2luRyIpCiAgICAgICAgICAgICAgICAgICAgOiAoYXIgPyAi2KrYrdiv2YrYqyDYrNiv2YrYryDZhdiq2KfYrTog2KfZhNil2LXY
r9in2LEgIiArIG5hbWUgOiAiTmV3IHVwZGF0ZSBhdmFpbGFibGU6IHZlcnNpb24gIiArIG5hbWUpOwogICAgICAgICAgICBTdHJp
bmcgdGV4dCA9IHRlc3QKICAgICAgICAgICAgICAgICAgICA/IChhciA/ICLZhNmIINmI2LXZhCDYp9mE2KXYtNi52KfYsSDYr9mH
INmK2KjZgtmJINin2YTYpdi02LnYp9ix2KfYqiDYtNi62KfZhNipIiA6ICJJZiB5b3UgY2FuIHNlZSB0aGlzLCBub3RpZmljYXRp
b25zIHdvcmsiKQogICAgICAgICAgICAgICAgICAgIDogKGFyID8gItin2LbYuti3INmE2YHYqtitINin2YTYqNix2YbYp9mF2Kwg
2YjYqtmG2LLZitmEINin2YTYqtit2K/ZitirIiA6ICJUYXAgdG8gb3BlbiB0aGUgYXBwIGFuZCBkb3dubG9hZCB0aGUgdXBkYXRl
Iik7CiAgICAgICAgICAgIGIuc2V0U21hbGxJY29uKGMuZ2V0QXBwbGljYXRpb25JbmZvKCkuaWNvbikKICAgICAgICAgICAgICAg
ICAgICAuc2V0Q29udGVudFRpdGxlKHRpdGxlKQogICAgICAgICAgICAgICAgICAgIC5zZXRDb250ZW50VGV4dCh0ZXh0KQogICAg
ICAgICAgICAgICAgICAgIC5zZXRDb250ZW50SW50ZW50KHBpKQogICAgICAgICAgICAgICAgICAgIC5zZXRBdXRvQ2FuY2VsKHRy
dWUpOwogICAgICAgICAgICBubS5ub3RpZnkoNTcwMSwgYi5idWlsZCgpKTsKICAgICAgICAgICAgcmV0dXJuIG51bGw7CiAgICAg
ICAgfSBjYXRjaCAoVGhyb3dhYmxlIHQpIHsKICAgICAgICAgICAgcmV0dXJuICJub3RpZnkgZmFpbGVkOiAiICsgdC5nZXRDbGFz
cygpLmdldFNpbXBsZU5hbWUoKTsKICAgICAgICB9CiAgICB9Cn0K
"""

TEST_NOTIFY_JS = "(function(){if(window.__ykTestNotify)return;window.__ykTestNotify=1;var n=0,t=0;function hook(){var v=document.getElementById('ver');if(!v){setTimeout(hook,800);return}v.addEventListener('click',function(){var now=Date.now();if(now-t>1200)n=0;t=now;n++;if(n<5)return;n=0;var r='error';try{r=String(YK.testNotify())}catch(e){r='error'}var ar={'permission denied':'الإذن مرفوض — الإشعارات مش مسموحة للبرنامج من إعدادات أندرويد','notifications off':'الإشعارات متقفلة للبرنامج من إعدادات النظام','channel blocked':'قناة الإشعارات متقفلة — افتح إعدادات الإشعارات وفعّلها','no launch intent':'مشكلة في فتح البرنامج','no NotificationManager':'النظام مش راضي يديني خدمة الإشعارات'};var m=(r==='ok')?'تم إرسال إشعار تجريبي':'مش قادر أبعت إشعار: '+(ar[r]||r);var d=document.createElement('div');d.textContent=m;d.style.cssText='position:fixed;left:12px;right:12px;bottom:74px;z-index:2147483000;background:#1d1d1d;color:#fff;border:1px solid #4fd1e0;border-radius:12px;padding:12px;font:600 15px system-ui;direction:rtl;text-align:center';document.body.appendChild(d);setTimeout(function(){try{d.remove()}catch(e){}},6000)})}hook()})();"

MAIN_OLD_FIELD = "    private UpdateManager updater;\n"
MAIN_NEW_FIELD = ("    private UpdateManager updater;\n"
                  "    private long lastFgCheck;\n"
                  "    private boolean testNotifyHooked;\n"
                  "    private static final String TEST_NOTIFY_JS = " + '"' + TEST_NOTIFY_JS.replace("\\", "\\\\").replace('"', '\\"') + '"' + ";\n")
MAIN_OLD_RESUME = """    protected void onResume() {
        super.onResume();
        if (web != null) {"""
MAIN_NEW_RESUME = """    protected void onResume() {
        super.onResume();
        // re-arm the hourly background check and look for new builds when the app comes back
        try {
            UpdateReceiver.schedule(getApplicationContext());
            long now = System.currentTimeMillis();
            if (now - lastFgCheck > 5L * 60 * 1000) {
                lastFgCheck = now;
                updater().check(false);
            }
        } catch (Throwable ignored) { }
        if (web != null) {"""
MAIN_OLD_INSTALL = """        @JavascriptInterface
        public void updateInstall(String url, String sha256, double versionCode) {
            updater().install(url, sha256, versionCode);
        }
"""
MAIN_NEW_INSTALL = MAIN_OLD_INSTALL + """
        /** Test builds only: post a notification right now and say why it failed. */
        @JavascriptInterface
        public String testNotify() {
            try {
                String why = UpdateReceiver.testNotify(getApplicationContext());
                return why == null ? "ok" : why;
            } catch (Throwable t) {
                return "error: " + t.getClass().getSimpleName();
            }
        }
"""
MAIN_OLD_PAGE = """            public void onPageFinished(WebView view, String url) {
                pageReady = true;
"""
MAIN_NEW_PAGE = """            public void onPageFinished(WebView view, String url) {
                pageReady = true;
                if (!testNotifyHooked && getPackageName().endsWith(".test")) {
                    testNotifyHooked = true;
                    view.evaluateJavascript(TEST_NOTIFY_JS, null);
                }
"""

root = sys.argv[1]
pkg = root.rstrip('/') + '/app/src/main/java/com/YouSaKinG/app/'
src = base64.b64decode(''.join(RECEIVER.split())).decode('utf-8')
rpath = pkg + 'UpdateReceiver.java'
io.open(rpath, 'w', encoding='utf-8', newline='').write(src)
mpath = pkg + 'MainActivity.java'
m = io.open(mpath, encoding='utf-8').read()
if 'lastFgCheck' not in m:
    assert m.count(MAIN_OLD_FIELD) == 1, 'updater field anchor'
    assert m.count(MAIN_OLD_RESUME) == 1, 'onResume anchor'
    m = m.replace(MAIN_OLD_FIELD, MAIN_NEW_FIELD, 1)
    m = m.replace(MAIN_OLD_RESUME, MAIN_NEW_RESUME, 1)
if 'testNotifyHooked' not in m:
    assert m.count(MAIN_OLD_INSTALL) == 1, 'updateInstall anchor'
    assert m.count(MAIN_OLD_PAGE) == 1, 'onPageFinished anchor'
    m = m.replace(MAIN_OLD_INSTALL, MAIN_NEW_INSTALL, 1)
    m = m.replace(MAIN_OLD_PAGE, MAIN_NEW_PAGE, 1)
io.open(mpath, 'w', encoding='utf-8', newline='').write(m)
print('updfix: UpdateReceiver %d bytes, MainActivity %d bytes' % (
    len(io.open(rpath, 'rb').read()), len(io.open(mpath, 'rb').read())))
