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
CiAqIEJhY2tncm91bmQgY2hlY2sgb2YgdGhlIHZlcnNpb24gZmlsZSBldmVyeSA2IGhvdXJzICh0aGUgcHVzaCBpcyB0aGUgcHJp
bWFyeSBwYXRoKS4gUG9zdHMgYSBsb2NhbCBub3RpZmljYXRpb24gd2hlbiBhIG5ld2VyIGJ1aWxkIGV4aXN0cy4KICoKICogdjIg
KHdha2V1cCk6IHRoZSBjaGVjayBpcyBhcm1lZCBhcyBhIG9uZS1zaG90IFJUQ19XQUtFVVAgYWxhcm0gd2l0aCBzZXRBbmRBbGxv
d1doaWxlSWRsZSwgYW5kIHRoZQogKiByZWNlaXZlciByZS1hcm1zIGl0c2VsZiBhZnRlciBldmVyeSBydW4uIEEgcmVwZWF0aW5n
IFJUQyAobm9uLXdha2V1cCkgYWxhcm0gaXMgZGVmZXJyZWQgd2hpbGUgdGhlCiAqIHBob25lIGlzIGluIERvemUsIHdoaWNoIGlz
IHdoeSBhIG5ldyByZWxlYXNlIGNvdWxkIHNpdCB1bm5vdGljZWQgZm9yIGhvdXJzLgogKi8KcHVibGljIGNsYXNzIFVwZGF0ZVJl
Y2VpdmVyIGV4dGVuZHMgQnJvYWRjYXN0UmVjZWl2ZXIgewogICAgcHJpdmF0ZSBzdGF0aWMgZmluYWwgU3RyaW5nIEFDVElPTiA9
ICJjb20uWW91U2FLaW5HLmFwcC5VUERBVEVfQ0hFQ0siOwogICAgcHJpdmF0ZSBzdGF0aWMgZmluYWwgU3RyaW5nIENIQU5ORUwg
PSAieWtfdXBkYXRlIjsKICAgIHByaXZhdGUgc3RhdGljIGZpbmFsIGxvbmcgRVZFUlkgPSA2TCAqIDYwICogNjAgKiAxMDAwOwog
ICAgcHJpdmF0ZSBzdGF0aWMgZmluYWwgbG9uZyBGSVJTVCA9IDVMICogNjAgKiAxMDAwOwogICAgcHJpdmF0ZSBzdGF0aWMgZmlu
YWwgU3RyaW5nIFBSRUZTID0gInlrX3VwZCI7CgogICAgLyoqIEFybSB0aGUgbmV4dCBjaGVjay4gU2FmZSB0byBjYWxsIG9uIGV2
ZXJ5IGFwcCBzdGFydCwgb24gYm9vdCBhbmQgYWZ0ZXIgYW4gaW5zdGFsbC4gKi8KICAgIHN0YXRpYyB2b2lkIHNjaGVkdWxlKENv
bnRleHQgYykgewogICAgICAgIHNjaGVkdWxlKGMsIEZJUlNUKTsKICAgIH0KCiAgICBzdGF0aWMgdm9pZCBzY2hlZHVsZShDb250
ZXh0IGMsIGxvbmcgZGVsYXlNcykgewogICAgICAgIHRyeSB7CiAgICAgICAgICAgIEFsYXJtTWFuYWdlciBhbSA9IChBbGFybU1h
bmFnZXIpIGMuZ2V0U3lzdGVtU2VydmljZShDb250ZXh0LkFMQVJNX1NFUlZJQ0UpOwogICAgICAgICAgICBpZiAoYW0gPT0gbnVs
bCkgcmV0dXJuOwogICAgICAgICAgICBJbnRlbnQgaSA9IG5ldyBJbnRlbnQoYywgVXBkYXRlUmVjZWl2ZXIuY2xhc3MpLnNldEFj
dGlvbihBQ1RJT04pOwogICAgICAgICAgICBpbnQgZmwgPSBQZW5kaW5nSW50ZW50LkZMQUdfVVBEQVRFX0NVUlJFTlQgfCAoQnVp
bGQuVkVSU0lPTi5TREtfSU5UID49IDIzID8gUGVuZGluZ0ludGVudC5GTEFHX0lNTVVUQUJMRSA6IDApOwogICAgICAgICAgICBQ
ZW5kaW5nSW50ZW50IHBpID0gUGVuZGluZ0ludGVudC5nZXRCcm9hZGNhc3QoYywgNTcsIGksIGZsKTsKICAgICAgICAgICAgbG9u
ZyBhdCA9IFN5c3RlbS5jdXJyZW50VGltZU1pbGxpcygpICsgTWF0aC5tYXgoNjBMICogMTAwMCwgZGVsYXlNcyk7CiAgICAgICAg
ICAgIGlmIChCdWlsZC5WRVJTSU9OLlNES19JTlQgPj0gMjMpIHsKICAgICAgICAgICAgICAgIC8vIGZpcmVzIGluIERvemUgdG9v
LCBhbmQgd2FrZXMgdGhlIGRldmljZQogICAgICAgICAgICAgICAgYW0uc2V0QW5kQWxsb3dXaGlsZUlkbGUoQWxhcm1NYW5hZ2Vy
LlJUQ19XQUtFVVAsIGF0LCBwaSk7CiAgICAgICAgICAgIH0gZWxzZSB7CiAgICAgICAgICAgICAgICBhbS5zZXQoQWxhcm1NYW5h
Z2VyLlJUQ19XQUtFVVAsIGF0LCBwaSk7CiAgICAgICAgICAgIH0KICAgICAgICB9IGNhdGNoIChUaHJvd2FibGUgaWdub3JlZCkg
ewogICAgICAgIH0KICAgIH0KCiAgICBAT3ZlcnJpZGUKICAgIHB1YmxpYyB2b2lkIG9uUmVjZWl2ZShmaW5hbCBDb250ZXh0IGN0
eCwgSW50ZW50IGludGVudCkgewogICAgICAgIFN0cmluZyBhID0gaW50ZW50ID09IG51bGwgPyBudWxsIDogaW50ZW50LmdldEFj
dGlvbigpOwogICAgICAgIGlmIChJbnRlbnQuQUNUSU9OX0JPT1RfQ09NUExFVEVELmVxdWFscyhhKSB8fCBJbnRlbnQuQUNUSU9O
X01ZX1BBQ0tBR0VfUkVQTEFDRUQuZXF1YWxzKGEpKSB7CiAgICAgICAgICAgIHNjaGVkdWxlKGN0eCk7CiAgICAgICAgICAgIHJl
dHVybjsKICAgICAgICB9CiAgICAgICAgZmluYWwgUGVuZGluZ1Jlc3VsdCBwciA9IGdvQXN5bmMoKTsKICAgICAgICBuZXcgVGhy
ZWFkKCgpIC0+IHsKICAgICAgICAgICAgdHJ5IHsKICAgICAgICAgICAgICAgIGNoZWNrKGN0eC5nZXRBcHBsaWNhdGlvbkNvbnRl
eHQoKSk7CiAgICAgICAgICAgIH0gY2F0Y2ggKFRocm93YWJsZSBpZ25vcmVkKSB7CiAgICAgICAgICAgIH0gZmluYWxseSB7CiAg
ICAgICAgICAgICAgICAvLyBvbmUtc2hvdCBhbGFybTogYWx3YXlzIGFybSB0aGUgbmV4dCBvbmUsIGV2ZW4gd2hlbiB0aGUgY2hl
Y2sgZmFpbGVkCiAgICAgICAgICAgICAgICB0cnkgeyBzY2hlZHVsZShjdHguZ2V0QXBwbGljYXRpb25Db250ZXh0KCkpOyB9IGNh
dGNoIChUaHJvd2FibGUgaWdub3JlZCkgeyB9CiAgICAgICAgICAgICAgICBwci5maW5pc2goKTsKICAgICAgICAgICAgfQogICAg
ICAgIH0pLnN0YXJ0KCk7CiAgICB9CgogICAgQFN1cHByZXNzV2FybmluZ3MoImRlcHJlY2F0aW9uIikKICAgIHByaXZhdGUgc3Rh
dGljIGxvbmcgY3VycmVudENvZGUoQ29udGV4dCBjKSB0aHJvd3MgRXhjZXB0aW9uIHsKICAgICAgICBQYWNrYWdlSW5mbyBwaSA9
IGMuZ2V0UGFja2FnZU1hbmFnZXIoKS5nZXRQYWNrYWdlSW5mbyhjLmdldFBhY2thZ2VOYW1lKCksIDApOwogICAgICAgIHJldHVy
biBCdWlsZC5WRVJTSU9OLlNES19JTlQgPj0gMjggPyBwaS5nZXRMb25nVmVyc2lvbkNvZGUoKSA6IHBpLnZlcnNpb25Db2RlOwog
ICAgfQoKICAgIHByaXZhdGUgc3RhdGljIHZvaWQgbm90ZShDb250ZXh0IGMsIFN0cmluZyByZXN1bHQsIFN0cmluZyBlcnJvcikg
ewogICAgICAgIHRyeSB7CiAgICAgICAgICAgIFNoYXJlZFByZWZlcmVuY2VzIHNwID0gYy5nZXRTaGFyZWRQcmVmZXJlbmNlcyhQ
UkVGUywgQ29udGV4dC5NT0RFX1BSSVZBVEUpOwogICAgICAgICAgICBTaGFyZWRQcmVmZXJlbmNlcy5FZGl0b3IgZSA9IHNwLmVk
aXQoKS5wdXRMb25nKCJsYXN0Q2hlY2siLCBTeXN0ZW0uY3VycmVudFRpbWVNaWxsaXMoKSkucHV0U3RyaW5nKCJsYXN0UmVzdWx0
IiwgcmVzdWx0KTsKICAgICAgICAgICAgaWYgKGVycm9yID09IG51bGwpIGUucmVtb3ZlKCJsYXN0RXJyb3IiKTsgZWxzZSBlLnB1
dFN0cmluZygibGFzdEVycm9yIiwgZXJyb3IubGVuZ3RoKCkgPiAxODAgPyBlcnJvci5zdWJzdHJpbmcoMCwgMTgwKSA6IGVycm9y
KTsKICAgICAgICAgICAgZS5hcHBseSgpOwogICAgICAgIH0gY2F0Y2ggKFRocm93YWJsZSBpZ25vcmVkKSB7CiAgICAgICAgfQog
ICAgfQoKICAgIHByaXZhdGUgc3RhdGljIHZvaWQgY2hlY2soQ29udGV4dCBjKSB7CiAgICAgICAgSHR0cFVSTENvbm5lY3Rpb24g
aCA9IG51bGw7CiAgICAgICAgdHJ5IHsKICAgICAgICAgICAgaCA9IChIdHRwVVJMQ29ubmVjdGlvbikgbmV3IFVSTChVcGRhdGVN
YW5hZ2VyLmJhc2UgKyAibGF0ZXN0L2Rvd25sb2FkL3ZlcnNpb24uanNvbiIpLm9wZW5Db25uZWN0aW9uKCk7CiAgICAgICAgICAg
IGguc2V0Q29ubmVjdFRpbWVvdXQoMTUwMDApOwogICAgICAgICAgICBoLnNldFJlYWRUaW1lb3V0KDMwMDAwKTsKICAgICAgICAg
ICAgaC5zZXRJbnN0YW5jZUZvbGxvd1JlZGlyZWN0cyh0cnVlKTsKICAgICAgICAgICAgaC5zZXRSZXF1ZXN0UHJvcGVydHkoIlVz
ZXItQWdlbnQiLCAiWW91U2FLaW5HLVVwZGF0ZXIiKTsKICAgICAgICAgICAgaW50IGNvZGUgPSBoLmdldFJlc3BvbnNlQ29kZSgp
OwogICAgICAgICAgICBpZiAoY29kZSAhPSAyMDApIHsKICAgICAgICAgICAgICAgIG5vdGUoYywgImh0dHAiLCAiSFRUUCAiICsg
Y29kZSk7CiAgICAgICAgICAgICAgICByZXR1cm47CiAgICAgICAgICAgIH0KICAgICAgICAgICAgSW5wdXRTdHJlYW0gaW4gPSBo
LmdldElucHV0U3RyZWFtKCk7CiAgICAgICAgICAgIEJ5dGVBcnJheU91dHB1dFN0cmVhbSBibyA9IG5ldyBCeXRlQXJyYXlPdXRw
dXRTdHJlYW0oKTsKICAgICAgICAgICAgYnl0ZVtdIGJ1ZiA9IG5ldyBieXRlWzQwOTZdOwogICAgICAgICAgICBpbnQgbjsKICAg
ICAgICAgICAgd2hpbGUgKChuID0gaW4ucmVhZChidWYpKSA+IDApIHsKICAgICAgICAgICAgICAgIGJvLndyaXRlKGJ1ZiwgMCwg
bik7CiAgICAgICAgICAgICAgICBpZiAoYm8uc2l6ZSgpID4gMjAwMDApIHsKICAgICAgICAgICAgICAgICAgICBub3RlKGMsICJl
cnJvciIsICJ2ZXJzaW9uLmpzb24gdG9vIGxhcmdlIik7CiAgICAgICAgICAgICAgICAgICAgcmV0dXJuOwogICAgICAgICAgICAg
ICAgfQogICAgICAgICAgICB9CiAgICAgICAgICAgIEpTT05PYmplY3QgbyA9IG5ldyBKU09OT2JqZWN0KGJvLnRvU3RyaW5nKCJV
VEYtOCIpKTsKICAgICAgICAgICAgbG9uZyB2YyA9IG8ub3B0TG9uZygidmVyc2lvbkNvZGUiLCAwKTsKICAgICAgICAgICAgaWYg
KHZjIDw9IGN1cnJlbnRDb2RlKGMpKSB7CiAgICAgICAgICAgICAgICBub3RlKGMsICJsYXRlc3QiLCBudWxsKTsKICAgICAgICAg
ICAgICAgIHJldHVybjsKICAgICAgICAgICAgfQogICAgICAgICAgICBTaGFyZWRQcmVmZXJlbmNlcyBzcCA9IGMuZ2V0U2hhcmVk
UHJlZmVyZW5jZXMoUFJFRlMsIENvbnRleHQuTU9ERV9QUklWQVRFKTsKICAgICAgICAgICAgaWYgKHNwLmdldExvbmcoIm5vdGlm
aWVkIiwgMCkgPj0gdmMpIHsKICAgICAgICAgICAgICAgIG5vdGUoYywgImFscmVhZHktbm90aWZpZWQiLCBudWxsKTsKICAgICAg
ICAgICAgICAgIHJldHVybjsKICAgICAgICAgICAgfQogICAgICAgICAgICBTdHJpbmcgbmFtZSA9IG8ub3B0U3RyaW5nKCJ2ZXJz
aW9uTmFtZSIsIFN0cmluZy52YWx1ZU9mKHZjKSk7CiAgICAgICAgICAgIFN0cmluZyB3aHkgPSBub3RpZnlVc2VyKGMsIG5hbWUs
IGZhbHNlKTsKICAgICAgICAgICAgaWYgKHdoeSA9PSBudWxsKSB7CiAgICAgICAgICAgICAgICAvLyBvbmx5IHJlbWVtYmVyIGl0
IG9uY2UgdGhlIG5vdGlmaWNhdGlvbiByZWFsbHkgcmVhY2hlZCB0aGUgc2hhZGUKICAgICAgICAgICAgICAgIHNwLmVkaXQoKS5w
dXRMb25nKCJub3RpZmllZCIsIHZjKS5hcHBseSgpOwogICAgICAgICAgICAgICAgbm90ZShjLCAibm90aWZpZWQiLCBudWxsKTsK
ICAgICAgICAgICAgfSBlbHNlIHsKICAgICAgICAgICAgICAgIG5vdGUoYywgImJsb2NrZWQiLCB3aHkpOwogICAgICAgICAgICB9
CiAgICAgICAgfSBjYXRjaCAoVGhyb3dhYmxlIHQpIHsKICAgICAgICAgICAgbm90ZShjLCAiZXJyb3IiLCB0LmdldENsYXNzKCku
Z2V0U2ltcGxlTmFtZSgpICsgIjogIiArIHQuZ2V0TWVzc2FnZSgpKTsKICAgICAgICB9IGZpbmFsbHkgewogICAgICAgICAgICBp
ZiAoaCAhPSBudWxsKSB7CiAgICAgICAgICAgICAgICB0cnkgeyBoLmRpc2Nvbm5lY3QoKTsgfSBjYXRjaCAoVGhyb3dhYmxlIGln
bm9yZWQpIHsgfQogICAgICAgICAgICB9CiAgICAgICAgfQogICAgfQoKICAgIC8qKiBUZXN0IGJ1aWxkcyBvbmx5OiBwb3N0IGEg
bm90aWZpY2F0aW9uIHJpZ2h0IG5vdy4gTnVsbCB3aGVuIHBvc3RlZCwgb3RoZXJ3aXNlIHRoZSByZWFzb24uICovCiAgICBzdGF0
aWMgU3RyaW5nIHRlc3ROb3RpZnkoQ29udGV4dCBjKSB7CiAgICAgICAgcmV0dXJuIG5vdGlmeVVzZXIoYywgInRlc3QiLCB0cnVl
KTsKICAgIH0KCiAgICAvKiogUmV0dXJucyBudWxsIHdoZW4gdGhlIG5vdGlmaWNhdGlvbiB3YXMgcG9zdGVkLCBvciBhIHNob3J0
IHJlYXNvbiB3aGVuIGl0IGNvdWxkIG5vdCBiZS4gKi8KICAgIHN0YXRpYyBTdHJpbmcgbm90aWZ5VXNlcihDb250ZXh0IGMsIFN0
cmluZyBuYW1lLCBib29sZWFuIHRlc3QpIHsKICAgICAgICB0cnkgewogICAgICAgICAgICBOb3RpZmljYXRpb25NYW5hZ2VyIG5t
ID0gKE5vdGlmaWNhdGlvbk1hbmFnZXIpIGMuZ2V0U3lzdGVtU2VydmljZShDb250ZXh0Lk5PVElGSUNBVElPTl9TRVJWSUNFKTsK
ICAgICAgICAgICAgaWYgKG5tID09IG51bGwpIHJldHVybiAibm8gTm90aWZpY2F0aW9uTWFuYWdlciI7CiAgICAgICAgICAgIGlm
IChCdWlsZC5WRVJTSU9OLlNES19JTlQgPj0gMzMKICAgICAgICAgICAgICAgICAgICAmJiBjLmNoZWNrU2VsZlBlcm1pc3Npb24o
ImFuZHJvaWQucGVybWlzc2lvbi5QT1NUX05PVElGSUNBVElPTlMiKSAhPSBhbmRyb2lkLmNvbnRlbnQucG0uUGFja2FnZU1hbmFn
ZXIuUEVSTUlTU0lPTl9HUkFOVEVEKSB7CiAgICAgICAgICAgICAgICByZXR1cm4gInBlcm1pc3Npb24gZGVuaWVkIjsKICAgICAg
ICAgICAgfQogICAgICAgICAgICBpZiAoQnVpbGQuVkVSU0lPTi5TREtfSU5UID49IDI0ICYmICFubS5hcmVOb3RpZmljYXRpb25z
RW5hYmxlZCgpKSByZXR1cm4gIm5vdGlmaWNhdGlvbnMgb2ZmIjsKICAgICAgICAgICAgYm9vbGVhbiBhciA9IExvY2FsZS5nZXRE
ZWZhdWx0KCkuZ2V0TGFuZ3VhZ2UoKS5lcXVhbHMoImFyIik7CiAgICAgICAgICAgIGlmIChCdWlsZC5WRVJTSU9OLlNES19JTlQg
Pj0gMjYpIHsKICAgICAgICAgICAgICAgIE5vdGlmaWNhdGlvbkNoYW5uZWwgY2ggPSBubS5nZXROb3RpZmljYXRpb25DaGFubmVs
KENIQU5ORUwpOwogICAgICAgICAgICAgICAgaWYgKGNoID09IG51bGwpIHsKICAgICAgICAgICAgICAgICAgICBubS5jcmVhdGVO
b3RpZmljYXRpb25DaGFubmVsKG5ldyBOb3RpZmljYXRpb25DaGFubmVsKENIQU5ORUwsIGFyID8gItin2YTYqtit2K/Zitir2KfY
qiIgOiAiVXBkYXRlcyIsIE5vdGlmaWNhdGlvbk1hbmFnZXIuSU1QT1JUQU5DRV9ERUZBVUxUKSk7CiAgICAgICAgICAgICAgICB9
IGVsc2UgaWYgKGNoLmdldEltcG9ydGFuY2UoKSA9PSBOb3RpZmljYXRpb25NYW5hZ2VyLklNUE9SVEFOQ0VfTk9ORSkgewogICAg
ICAgICAgICAgICAgICAgIHJldHVybiAiY2hhbm5lbCBibG9ja2VkIjsKICAgICAgICAgICAgICAgIH0KICAgICAgICAgICAgfQog
ICAgICAgICAgICBJbnRlbnQgb3BlbiA9IGMuZ2V0UGFja2FnZU1hbmFnZXIoKS5nZXRMYXVuY2hJbnRlbnRGb3JQYWNrYWdlKGMu
Z2V0UGFja2FnZU5hbWUoKSk7CiAgICAgICAgICAgIGlmIChvcGVuID09IG51bGwpIHJldHVybiAibm8gbGF1bmNoIGludGVudCI7
CiAgICAgICAgICAgIG9wZW4uYWRkRmxhZ3MoSW50ZW50LkZMQUdfQUNUSVZJVFlfTkVXX1RBU0sgfCBJbnRlbnQuRkxBR19BQ1RJ
VklUWV9DTEVBUl9UT1ApOwogICAgICAgICAgICBpbnQgZmwgPSBQZW5kaW5nSW50ZW50LkZMQUdfVVBEQVRFX0NVUlJFTlQgfCAo
QnVpbGQuVkVSU0lPTi5TREtfSU5UID49IDIzID8gUGVuZGluZ0ludGVudC5GTEFHX0lNTVVUQUJMRSA6IDApOwogICAgICAgICAg
ICBQZW5kaW5nSW50ZW50IHBpID0gUGVuZGluZ0ludGVudC5nZXRBY3Rpdml0eShjLCA1OCwgb3BlbiwgZmwpOwogICAgICAgICAg
ICBOb3RpZmljYXRpb24uQnVpbGRlciBiID0gQnVpbGQuVkVSU0lPTi5TREtfSU5UID49IDI2ID8gbmV3IE5vdGlmaWNhdGlvbi5C
dWlsZGVyKGMsIENIQU5ORUwpIDogbmV3IE5vdGlmaWNhdGlvbi5CdWlsZGVyKGMpOwogICAgICAgICAgICBTdHJpbmcgdGl0bGUg
PSB0ZXN0CiAgICAgICAgICAgICAgICAgICAgPyAoYXIgPyAi2KXYtNi52KfYsSDYqtis2LHZitio2Yog2YXZhiBZb3VTYUtpbkci
IDogIlRlc3Qgbm90aWZpY2F0aW9uIGZyb20gWW91U2FLaW5HIikKICAgICAgICAgICAgICAgICAgICA6IChhciA/ICLYqtit2K/Z
itirINis2K/ZitivINmF2KrYp9itOiDYp9mE2KXYtdiv2KfYsSAiICsgbmFtZSA6ICJOZXcgdXBkYXRlIGF2YWlsYWJsZTogdmVy
c2lvbiAiICsgbmFtZSk7CiAgICAgICAgICAgIFN0cmluZyB0ZXh0ID0gdGVzdAogICAgICAgICAgICAgICAgICAgID8gKGFyID8g
ItmE2Ygg2YjYtdmEINin2YTYpdi02LnYp9ixINiv2Ycg2YrYqNmC2Ykg2KfZhNil2LTYudin2LHYp9iqINi02LrYp9mE2KkiIDog
IklmIHlvdSBjYW4gc2VlIHRoaXMsIG5vdGlmaWNhdGlvbnMgd29yayIpCiAgICAgICAgICAgICAgICAgICAgOiAoYXIgPyAi2KfY
tti62Lcg2YTZgdiq2K0g2KfZhNio2LHZhtin2YXYrCDZiNiq2YbYstmK2YQg2KfZhNiq2K3Yr9mK2KsiIDogIlRhcCB0byBvcGVu
IHRoZSBhcHAgYW5kIGRvd25sb2FkIHRoZSB1cGRhdGUiKTsKICAgICAgICAgICAgYi5zZXRTbWFsbEljb24oYy5nZXRBcHBsaWNh
dGlvbkluZm8oKS5pY29uKQogICAgICAgICAgICAgICAgICAgIC5zZXRDb250ZW50VGl0bGUodGl0bGUpCiAgICAgICAgICAgICAg
ICAgICAgLnNldENvbnRlbnRUZXh0KHRleHQpCiAgICAgICAgICAgICAgICAgICAgLnNldENvbnRlbnRJbnRlbnQocGkpCiAgICAg
ICAgICAgICAgICAgICAgLnNldEF1dG9DYW5jZWwodHJ1ZSk7CiAgICAgICAgICAgIG5tLm5vdGlmeSg1NzAxLCBiLmJ1aWxkKCkp
OwogICAgICAgICAgICByZXR1cm4gbnVsbDsKICAgICAgICB9IGNhdGNoIChUaHJvd2FibGUgdCkgewogICAgICAgICAgICByZXR1
cm4gIm5vdGlmeSBmYWlsZWQ6ICIgKyB0LmdldENsYXNzKCkuZ2V0U2ltcGxlTmFtZSgpOwogICAgICAgIH0KICAgIH0KfQo=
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
