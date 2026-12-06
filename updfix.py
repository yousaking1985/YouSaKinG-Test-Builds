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
CiAqIEJhY2tncm91bmQgY2hlY2sgb2YgdGhlIHZlcnNpb24gZmlsZSBvbmNlIGFuIGhvdXIuIFBvc3RzIGEgbG9jYWwgbm90aWZp
Y2F0aW9uIHdoZW4gYSBuZXdlciBidWlsZCBleGlzdHMuCiAqCiAqIHYyICh3YWtldXApOiB0aGUgY2hlY2sgaXMgYXJtZWQgYXMg
YSBvbmUtc2hvdCBSVENfV0FLRVVQIGFsYXJtIHdpdGggc2V0QW5kQWxsb3dXaGlsZUlkbGUsIGFuZCB0aGUKICogcmVjZWl2ZXIg
cmUtYXJtcyBpdHNlbGYgYWZ0ZXIgZXZlcnkgcnVuLiBBIHJlcGVhdGluZyBSVEMgKG5vbi13YWtldXApIGFsYXJtIGlzIGRlZmVy
cmVkIHdoaWxlIHRoZQogKiBwaG9uZSBpcyBpbiBEb3plLCB3aGljaCBpcyB3aHkgYSBuZXcgcmVsZWFzZSBjb3VsZCBzaXQgdW5u
b3RpY2VkIGZvciBob3Vycy4KICovCnB1YmxpYyBjbGFzcyBVcGRhdGVSZWNlaXZlciBleHRlbmRzIEJyb2FkY2FzdFJlY2VpdmVy
IHsKICAgIHByaXZhdGUgc3RhdGljIGZpbmFsIFN0cmluZyBBQ1RJT04gPSAiY29tLllvdVNhS2luRy5hcHAuVVBEQVRFX0NIRUNL
IjsKICAgIHByaXZhdGUgc3RhdGljIGZpbmFsIFN0cmluZyBDSEFOTkVMID0gInlrX3VwZGF0ZSI7CiAgICBwcml2YXRlIHN0YXRp
YyBmaW5hbCBsb25nIEVWRVJZID0gNjBMICogNjAgKiAxMDAwOwogICAgcHJpdmF0ZSBzdGF0aWMgZmluYWwgbG9uZyBGSVJTVCA9
IEVWRVJZIC8gMjsKICAgIHByaXZhdGUgc3RhdGljIGZpbmFsIFN0cmluZyBQUkVGUyA9ICJ5a191cGQiOwoKICAgIC8qKiBBcm0g
dGhlIG5leHQgY2hlY2suIFNhZmUgdG8gY2FsbCBvbiBldmVyeSBhcHAgc3RhcnQsIG9uIGJvb3QgYW5kIGFmdGVyIGFuIGluc3Rh
bGwuICovCiAgICBzdGF0aWMgdm9pZCBzY2hlZHVsZShDb250ZXh0IGMpIHsKICAgICAgICBzY2hlZHVsZShjLCBGSVJTVCk7CiAg
ICB9CgogICAgc3RhdGljIHZvaWQgc2NoZWR1bGUoQ29udGV4dCBjLCBsb25nIGRlbGF5TXMpIHsKICAgICAgICB0cnkgewogICAg
ICAgICAgICBBbGFybU1hbmFnZXIgYW0gPSAoQWxhcm1NYW5hZ2VyKSBjLmdldFN5c3RlbVNlcnZpY2UoQ29udGV4dC5BTEFSTV9T
RVJWSUNFKTsKICAgICAgICAgICAgaWYgKGFtID09IG51bGwpIHJldHVybjsKICAgICAgICAgICAgSW50ZW50IGkgPSBuZXcgSW50
ZW50KGMsIFVwZGF0ZVJlY2VpdmVyLmNsYXNzKS5zZXRBY3Rpb24oQUNUSU9OKTsKICAgICAgICAgICAgaW50IGZsID0gUGVuZGlu
Z0ludGVudC5GTEFHX1VQREFURV9DVVJSRU5UIHwgKEJ1aWxkLlZFUlNJT04uU0RLX0lOVCA+PSAyMyA/IFBlbmRpbmdJbnRlbnQu
RkxBR19JTU1VVEFCTEUgOiAwKTsKICAgICAgICAgICAgUGVuZGluZ0ludGVudCBwaSA9IFBlbmRpbmdJbnRlbnQuZ2V0QnJvYWRj
YXN0KGMsIDU3LCBpLCBmbCk7CiAgICAgICAgICAgIGxvbmcgYXQgPSBTeXN0ZW0uY3VycmVudFRpbWVNaWxsaXMoKSArIE1hdGgu
bWF4KDYwTCAqIDEwMDAsIGRlbGF5TXMpOwogICAgICAgICAgICBpZiAoQnVpbGQuVkVSU0lPTi5TREtfSU5UID49IDIzKSB7CiAg
ICAgICAgICAgICAgICAvLyBmaXJlcyBpbiBEb3plIHRvbywgYW5kIHdha2VzIHRoZSBkZXZpY2UKICAgICAgICAgICAgICAgIGFt
LnNldEFuZEFsbG93V2hpbGVJZGxlKEFsYXJtTWFuYWdlci5SVENfV0FLRVVQLCBhdCwgcGkpOwogICAgICAgICAgICB9IGVsc2Ug
ewogICAgICAgICAgICAgICAgYW0uc2V0KEFsYXJtTWFuYWdlci5SVENfV0FLRVVQLCBhdCwgcGkpOwogICAgICAgICAgICB9CiAg
ICAgICAgfSBjYXRjaCAoVGhyb3dhYmxlIGlnbm9yZWQpIHsKICAgICAgICB9CiAgICB9CgogICAgQE92ZXJyaWRlCiAgICBwdWJs
aWMgdm9pZCBvblJlY2VpdmUoZmluYWwgQ29udGV4dCBjdHgsIEludGVudCBpbnRlbnQpIHsKICAgICAgICBTdHJpbmcgYSA9IGlu
dGVudCA9PSBudWxsID8gbnVsbCA6IGludGVudC5nZXRBY3Rpb24oKTsKICAgICAgICBpZiAoSW50ZW50LkFDVElPTl9CT09UX0NP
TVBMRVRFRC5lcXVhbHMoYSkgfHwgSW50ZW50LkFDVElPTl9NWV9QQUNLQUdFX1JFUExBQ0VELmVxdWFscyhhKSkgewogICAgICAg
ICAgICBzY2hlZHVsZShjdHgpOwogICAgICAgICAgICByZXR1cm47CiAgICAgICAgfQogICAgICAgIGZpbmFsIFBlbmRpbmdSZXN1
bHQgcHIgPSBnb0FzeW5jKCk7CiAgICAgICAgbmV3IFRocmVhZCgoKSAtPiB7CiAgICAgICAgICAgIHRyeSB7CiAgICAgICAgICAg
ICAgICBjaGVjayhjdHguZ2V0QXBwbGljYXRpb25Db250ZXh0KCkpOwogICAgICAgICAgICB9IGNhdGNoIChUaHJvd2FibGUgaWdu
b3JlZCkgewogICAgICAgICAgICB9IGZpbmFsbHkgewogICAgICAgICAgICAgICAgLy8gb25lLXNob3QgYWxhcm06IGFsd2F5cyBh
cm0gdGhlIG5leHQgb25lLCBldmVuIHdoZW4gdGhlIGNoZWNrIGZhaWxlZAogICAgICAgICAgICAgICAgdHJ5IHsgc2NoZWR1bGUo
Y3R4LmdldEFwcGxpY2F0aW9uQ29udGV4dCgpKTsgfSBjYXRjaCAoVGhyb3dhYmxlIGlnbm9yZWQpIHsgfQogICAgICAgICAgICAg
ICAgcHIuZmluaXNoKCk7CiAgICAgICAgICAgIH0KICAgICAgICB9KS5zdGFydCgpOwogICAgfQoKICAgIEBTdXBwcmVzc1dhcm5p
bmdzKCJkZXByZWNhdGlvbiIpCiAgICBwcml2YXRlIHN0YXRpYyBsb25nIGN1cnJlbnRDb2RlKENvbnRleHQgYykgdGhyb3dzIEV4
Y2VwdGlvbiB7CiAgICAgICAgUGFja2FnZUluZm8gcGkgPSBjLmdldFBhY2thZ2VNYW5hZ2VyKCkuZ2V0UGFja2FnZUluZm8oYy5n
ZXRQYWNrYWdlTmFtZSgpLCAwKTsKICAgICAgICByZXR1cm4gQnVpbGQuVkVSU0lPTi5TREtfSU5UID49IDI4ID8gcGkuZ2V0TG9u
Z1ZlcnNpb25Db2RlKCkgOiBwaS52ZXJzaW9uQ29kZTsKICAgIH0KCiAgICBwcml2YXRlIHN0YXRpYyB2b2lkIG5vdGUoQ29udGV4
dCBjLCBTdHJpbmcgcmVzdWx0LCBTdHJpbmcgZXJyb3IpIHsKICAgICAgICB0cnkgewogICAgICAgICAgICBTaGFyZWRQcmVmZXJl
bmNlcyBzcCA9IGMuZ2V0U2hhcmVkUHJlZmVyZW5jZXMoUFJFRlMsIENvbnRleHQuTU9ERV9QUklWQVRFKTsKICAgICAgICAgICAg
U2hhcmVkUHJlZmVyZW5jZXMuRWRpdG9yIGUgPSBzcC5lZGl0KCkucHV0TG9uZygibGFzdENoZWNrIiwgU3lzdGVtLmN1cnJlbnRU
aW1lTWlsbGlzKCkpLnB1dFN0cmluZygibGFzdFJlc3VsdCIsIHJlc3VsdCk7CiAgICAgICAgICAgIGlmIChlcnJvciA9PSBudWxs
KSBlLnJlbW92ZSgibGFzdEVycm9yIik7IGVsc2UgZS5wdXRTdHJpbmcoImxhc3RFcnJvciIsIGVycm9yLmxlbmd0aCgpID4gMTgw
ID8gZXJyb3Iuc3Vic3RyaW5nKDAsIDE4MCkgOiBlcnJvcik7CiAgICAgICAgICAgIGUuYXBwbHkoKTsKICAgICAgICB9IGNhdGNo
IChUaHJvd2FibGUgaWdub3JlZCkgewogICAgICAgIH0KICAgIH0KCiAgICBwcml2YXRlIHN0YXRpYyB2b2lkIGNoZWNrKENvbnRl
eHQgYykgewogICAgICAgIEh0dHBVUkxDb25uZWN0aW9uIGggPSBudWxsOwogICAgICAgIHRyeSB7CiAgICAgICAgICAgIGggPSAo
SHR0cFVSTENvbm5lY3Rpb24pIG5ldyBVUkwoVXBkYXRlTWFuYWdlci5iYXNlICsgImxhdGVzdC9kb3dubG9hZC92ZXJzaW9uLmpz
b24iKS5vcGVuQ29ubmVjdGlvbigpOwogICAgICAgICAgICBoLnNldENvbm5lY3RUaW1lb3V0KDE1MDAwKTsKICAgICAgICAgICAg
aC5zZXRSZWFkVGltZW91dCgzMDAwMCk7CiAgICAgICAgICAgIGguc2V0SW5zdGFuY2VGb2xsb3dSZWRpcmVjdHModHJ1ZSk7CiAg
ICAgICAgICAgIGguc2V0UmVxdWVzdFByb3BlcnR5KCJVc2VyLUFnZW50IiwgIllvdVNhS2luRy1VcGRhdGVyIik7CiAgICAgICAg
ICAgIGludCBjb2RlID0gaC5nZXRSZXNwb25zZUNvZGUoKTsKICAgICAgICAgICAgaWYgKGNvZGUgIT0gMjAwKSB7CiAgICAgICAg
ICAgICAgICBub3RlKGMsICJodHRwIiwgIkhUVFAgIiArIGNvZGUpOwogICAgICAgICAgICAgICAgcmV0dXJuOwogICAgICAgICAg
ICB9CiAgICAgICAgICAgIElucHV0U3RyZWFtIGluID0gaC5nZXRJbnB1dFN0cmVhbSgpOwogICAgICAgICAgICBCeXRlQXJyYXlP
dXRwdXRTdHJlYW0gYm8gPSBuZXcgQnl0ZUFycmF5T3V0cHV0U3RyZWFtKCk7CiAgICAgICAgICAgIGJ5dGVbXSBidWYgPSBuZXcg
Ynl0ZVs0MDk2XTsKICAgICAgICAgICAgaW50IG47CiAgICAgICAgICAgIHdoaWxlICgobiA9IGluLnJlYWQoYnVmKSkgPiAwKSB7
CiAgICAgICAgICAgICAgICBiby53cml0ZShidWYsIDAsIG4pOwogICAgICAgICAgICAgICAgaWYgKGJvLnNpemUoKSA+IDIwMDAw
KSB7CiAgICAgICAgICAgICAgICAgICAgbm90ZShjLCAiZXJyb3IiLCAidmVyc2lvbi5qc29uIHRvbyBsYXJnZSIpOwogICAgICAg
ICAgICAgICAgICAgIHJldHVybjsKICAgICAgICAgICAgICAgIH0KICAgICAgICAgICAgfQogICAgICAgICAgICBKU09OT2JqZWN0
IG8gPSBuZXcgSlNPTk9iamVjdChiby50b1N0cmluZygiVVRGLTgiKSk7CiAgICAgICAgICAgIGxvbmcgdmMgPSBvLm9wdExvbmco
InZlcnNpb25Db2RlIiwgMCk7CiAgICAgICAgICAgIGlmICh2YyA8PSBjdXJyZW50Q29kZShjKSkgewogICAgICAgICAgICAgICAg
bm90ZShjLCAibGF0ZXN0IiwgbnVsbCk7CiAgICAgICAgICAgICAgICByZXR1cm47CiAgICAgICAgICAgIH0KICAgICAgICAgICAg
U2hhcmVkUHJlZmVyZW5jZXMgc3AgPSBjLmdldFNoYXJlZFByZWZlcmVuY2VzKFBSRUZTLCBDb250ZXh0Lk1PREVfUFJJVkFURSk7
CiAgICAgICAgICAgIGlmIChzcC5nZXRMb25nKCJub3RpZmllZCIsIDApID49IHZjKSB7CiAgICAgICAgICAgICAgICBub3RlKGMs
ICJhbHJlYWR5LW5vdGlmaWVkIiwgbnVsbCk7CiAgICAgICAgICAgICAgICByZXR1cm47CiAgICAgICAgICAgIH0KICAgICAgICAg
ICAgU3RyaW5nIG5hbWUgPSBvLm9wdFN0cmluZygidmVyc2lvbk5hbWUiLCBTdHJpbmcudmFsdWVPZih2YykpOwogICAgICAgICAg
ICBTdHJpbmcgd2h5ID0gbm90aWZ5VXNlcihjLCBuYW1lLCBmYWxzZSk7CiAgICAgICAgICAgIGlmICh3aHkgPT0gbnVsbCkgewog
ICAgICAgICAgICAgICAgLy8gb25seSByZW1lbWJlciBpdCBvbmNlIHRoZSBub3RpZmljYXRpb24gcmVhbGx5IHJlYWNoZWQgdGhl
IHNoYWRlCiAgICAgICAgICAgICAgICBzcC5lZGl0KCkucHV0TG9uZygibm90aWZpZWQiLCB2YykuYXBwbHkoKTsKICAgICAgICAg
ICAgICAgIG5vdGUoYywgIm5vdGlmaWVkIiwgbnVsbCk7CiAgICAgICAgICAgIH0gZWxzZSB7CiAgICAgICAgICAgICAgICBub3Rl
KGMsICJibG9ja2VkIiwgd2h5KTsKICAgICAgICAgICAgfQogICAgICAgIH0gY2F0Y2ggKFRocm93YWJsZSB0KSB7CiAgICAgICAg
ICAgIG5vdGUoYywgImVycm9yIiwgdC5nZXRDbGFzcygpLmdldFNpbXBsZU5hbWUoKSArICI6ICIgKyB0LmdldE1lc3NhZ2UoKSk7
CiAgICAgICAgfSBmaW5hbGx5IHsKICAgICAgICAgICAgaWYgKGggIT0gbnVsbCkgewogICAgICAgICAgICAgICAgdHJ5IHsgaC5k
aXNjb25uZWN0KCk7IH0gY2F0Y2ggKFRocm93YWJsZSBpZ25vcmVkKSB7IH0KICAgICAgICAgICAgfQogICAgICAgIH0KICAgIH0K
CiAgICAvKiogVGVzdCBidWlsZHMgb25seTogcG9zdCBhIG5vdGlmaWNhdGlvbiByaWdodCBub3cuIE51bGwgd2hlbiBwb3N0ZWQs
IG90aGVyd2lzZSB0aGUgcmVhc29uLiAqLwogICAgc3RhdGljIFN0cmluZyB0ZXN0Tm90aWZ5KENvbnRleHQgYykgewogICAgICAg
IHJldHVybiBub3RpZnlVc2VyKGMsICJ0ZXN0IiwgdHJ1ZSk7CiAgICB9CgogICAgLyoqIFJldHVybnMgbnVsbCB3aGVuIHRoZSBu
b3RpZmljYXRpb24gd2FzIHBvc3RlZCwgb3IgYSBzaG9ydCByZWFzb24gd2hlbiBpdCBjb3VsZCBub3QgYmUuICovCiAgICBzdGF0
aWMgU3RyaW5nIG5vdGlmeVVzZXIoQ29udGV4dCBjLCBTdHJpbmcgbmFtZSwgYm9vbGVhbiB0ZXN0KSB7CiAgICAgICAgdHJ5IHsK
ICAgICAgICAgICAgTm90aWZpY2F0aW9uTWFuYWdlciBubSA9IChOb3RpZmljYXRpb25NYW5hZ2VyKSBjLmdldFN5c3RlbVNlcnZp
Y2UoQ29udGV4dC5OT1RJRklDQVRJT05fU0VSVklDRSk7CiAgICAgICAgICAgIGlmIChubSA9PSBudWxsKSByZXR1cm4gIm5vIE5v
dGlmaWNhdGlvbk1hbmFnZXIiOwogICAgICAgICAgICBpZiAoQnVpbGQuVkVSU0lPTi5TREtfSU5UID49IDMzCiAgICAgICAgICAg
ICAgICAgICAgJiYgYy5jaGVja1NlbGZQZXJtaXNzaW9uKCJhbmRyb2lkLnBlcm1pc3Npb24uUE9TVF9OT1RJRklDQVRJT05TIikg
IT0gYW5kcm9pZC5jb250ZW50LnBtLlBhY2thZ2VNYW5hZ2VyLlBFUk1JU1NJT05fR1JBTlRFRCkgewogICAgICAgICAgICAgICAg
cmV0dXJuICJwZXJtaXNzaW9uIGRlbmllZCI7CiAgICAgICAgICAgIH0KICAgICAgICAgICAgaWYgKEJ1aWxkLlZFUlNJT04uU0RL
X0lOVCA+PSAyNCAmJiAhbm0uYXJlTm90aWZpY2F0aW9uc0VuYWJsZWQoKSkgcmV0dXJuICJub3RpZmljYXRpb25zIG9mZiI7CiAg
ICAgICAgICAgIGJvb2xlYW4gYXIgPSBMb2NhbGUuZ2V0RGVmYXVsdCgpLmdldExhbmd1YWdlKCkuZXF1YWxzKCJhciIpOwogICAg
ICAgICAgICBpZiAoQnVpbGQuVkVSU0lPTi5TREtfSU5UID49IDI2KSB7CiAgICAgICAgICAgICAgICBOb3RpZmljYXRpb25DaGFu
bmVsIGNoID0gbm0uZ2V0Tm90aWZpY2F0aW9uQ2hhbm5lbChDSEFOTkVMKTsKICAgICAgICAgICAgICAgIGlmIChjaCA9PSBudWxs
KSB7CiAgICAgICAgICAgICAgICAgICAgbm0uY3JlYXRlTm90aWZpY2F0aW9uQ2hhbm5lbChuZXcgTm90aWZpY2F0aW9uQ2hhbm5l
bChDSEFOTkVMLCBhciA/ICLYp9mE2KrYrdiv2YrYq9in2KoiIDogIlVwZGF0ZXMiLCBOb3RpZmljYXRpb25NYW5hZ2VyLklNUE9S
VEFOQ0VfREVGQVVMVCkpOwogICAgICAgICAgICAgICAgfSBlbHNlIGlmIChjaC5nZXRJbXBvcnRhbmNlKCkgPT0gTm90aWZpY2F0
aW9uTWFuYWdlci5JTVBPUlRBTkNFX05PTkUpIHsKICAgICAgICAgICAgICAgICAgICByZXR1cm4gImNoYW5uZWwgYmxvY2tlZCI7
CiAgICAgICAgICAgICAgICB9CiAgICAgICAgICAgIH0KICAgICAgICAgICAgSW50ZW50IG9wZW4gPSBjLmdldFBhY2thZ2VNYW5h
Z2VyKCkuZ2V0TGF1bmNoSW50ZW50Rm9yUGFja2FnZShjLmdldFBhY2thZ2VOYW1lKCkpOwogICAgICAgICAgICBpZiAob3BlbiA9
PSBudWxsKSByZXR1cm4gIm5vIGxhdW5jaCBpbnRlbnQiOwogICAgICAgICAgICBvcGVuLmFkZEZsYWdzKEludGVudC5GTEFHX0FD
VElWSVRZX05FV19UQVNLIHwgSW50ZW50LkZMQUdfQUNUSVZJVFlfQ0xFQVJfVE9QKTsKICAgICAgICAgICAgaW50IGZsID0gUGVu
ZGluZ0ludGVudC5GTEFHX1VQREFURV9DVVJSRU5UIHwgKEJ1aWxkLlZFUlNJT04uU0RLX0lOVCA+PSAyMyA/IFBlbmRpbmdJbnRl
bnQuRkxBR19JTU1VVEFCTEUgOiAwKTsKICAgICAgICAgICAgUGVuZGluZ0ludGVudCBwaSA9IFBlbmRpbmdJbnRlbnQuZ2V0QWN0
aXZpdHkoYywgNTgsIG9wZW4sIGZsKTsKICAgICAgICAgICAgTm90aWZpY2F0aW9uLkJ1aWxkZXIgYiA9IEJ1aWxkLlZFUlNJT04u
U0RLX0lOVCA+PSAyNiA/IG5ldyBOb3RpZmljYXRpb24uQnVpbGRlcihjLCBDSEFOTkVMKSA6IG5ldyBOb3RpZmljYXRpb24uQnVp
bGRlcihjKTsKICAgICAgICAgICAgU3RyaW5nIHRpdGxlID0gdGVzdAogICAgICAgICAgICAgICAgICAgID8gKGFyID8gItil2LTY
udin2LEg2KrYrNix2YrYqNmKINmF2YYgWW91U2FLaW5HIiA6ICJUZXN0IG5vdGlmaWNhdGlvbiBmcm9tIFlvdVNhS2luRyIpCiAg
ICAgICAgICAgICAgICAgICAgOiAoYXIgPyAi2KrYrdiv2YrYqyDYrNiv2YrYryDZhdiq2KfYrTog2KfZhNil2LXYr9in2LEgIiAr
IG5hbWUgOiAiTmV3IHVwZGF0ZSBhdmFpbGFibGU6IHZlcnNpb24gIiArIG5hbWUpOwogICAgICAgICAgICBTdHJpbmcgdGV4dCA9
IHRlc3QKICAgICAgICAgICAgICAgICAgICA/IChhciA/ICLZhNmIINmI2LXZhCDYp9mE2KXYtNi52KfYsSDYr9mHINmK2KjZgtmJ
INin2YTYpdi02LnYp9ix2KfYqiDYtNi62KfZhNipIiA6ICJJZiB5b3UgY2FuIHNlZSB0aGlzLCBub3RpZmljYXRpb25zIHdvcmsi
KQogICAgICAgICAgICAgICAgICAgIDogKGFyID8gItin2LbYuti3INmE2YHYqtitINin2YTYqNix2YbYp9mF2Kwg2YjYqtmG2LLZ
itmEINin2YTYqtit2K/ZitirIiA6ICJUYXAgdG8gb3BlbiB0aGUgYXBwIGFuZCBkb3dubG9hZCB0aGUgdXBkYXRlIik7CiAgICAg
ICAgICAgIGIuc2V0U21hbGxJY29uKGMuZ2V0QXBwbGljYXRpb25JbmZvKCkuaWNvbikKICAgICAgICAgICAgICAgICAgICAuc2V0
Q29udGVudFRpdGxlKHRpdGxlKQogICAgICAgICAgICAgICAgICAgIC5zZXRDb250ZW50VGV4dCh0ZXh0KQogICAgICAgICAgICAg
ICAgICAgIC5zZXRDb250ZW50SW50ZW50KHBpKQogICAgICAgICAgICAgICAgICAgIC5zZXRBdXRvQ2FuY2VsKHRydWUpOwogICAg
ICAgICAgICBubS5ub3RpZnkoNTcwMSwgYi5idWlsZCgpKTsKICAgICAgICAgICAgcmV0dXJuIG51bGw7CiAgICAgICAgfSBjYXRj
aCAoVGhyb3dhYmxlIHQpIHsKICAgICAgICAgICAgcmV0dXJuICJub3RpZnkgZmFpbGVkOiAiICsgdC5nZXRDbGFzcygpLmdldFNp
bXBsZU5hbWUoKTsKICAgICAgICB9CiAgICB9Cn0K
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
