set -e

# ---- DIAG patches (temporary, remove before publishing)
(
python3 - <<'PY'
import base64,re
p='src/app/src/main/assets/www/index.html'
s=open(p,encoding='utf-8').read()
H=base64.b64decode('PHNjcmlwdCBpZD0ieWstZGlhZy1oZWFkIj4oZnVuY3Rpb24oKXsKIGlmKHdpbmRvdy5fX3lrRGlhZ0hlYWQpcmV0dXJuOyB3aW5kb3cuX195a0RpYWdIZWFkPTE7CiB3aW5kb3cuX195a0Vycj13aW5kb3cuX195a0Vycnx8W107CiBmdW5jdGlvbiBwdXNoKHMpe3RyeXtpZih3aW5kb3cuX195a0Vyci5sZW5ndGg8NSl3aW5kb3cuX195a0Vyci5wdXNoKFN0cmluZyhzKS5zbGljZSgwLDMyMCkpfWNhdGNoKF8pe319CiB3aW5kb3cuYWRkRXZlbnRMaXN0ZW5lcignZXJyb3InLGZ1bmN0aW9uKGUpewogIHRyeXsKICAgdmFyIHQ9ZSYmZS50YXJnZXQ7CiAgIGlmKHQmJnQhPT13aW5kb3cmJnQudGFnTmFtZSYmWydTQ1JJUFQnLCdMSU5LJywnSU1HJywnQVVESU8nLCdWSURFTyddLmluZGV4T2YodC50YWdOYW1lKTwwKXJldHVybjsKICAgdmFyIG09KGUmJmUubWVzc2FnZSl8fCgncmVzb3VyY2U6ICcrKHQmJnQudGFnTmFtZSkrJyAnKyh0JiZ0LnNyY3x8JycpKTsKICAgdmFyIHN0PShlJiZlLmVycm9yJiZlLmVycm9yLnN0YWNrKT9TdHJpbmcoZS5lcnJvci5zdGFjaykuc3BsaXQoJ1xuJykuc2xpY2UoMSwyKS5qb2luKCcnKTonJzsKICAgcHVzaChtKyhzdD8oJyBAICcrc3QpOicnKSk7CiAgfWNhdGNoKF8pe30KIH0sdHJ1ZSk7CiB3aW5kb3cuYWRkRXZlbnRMaXN0ZW5lcigndW5oYW5kbGVkcmVqZWN0aW9uJyxmdW5jdGlvbihlKXt0cnl7dmFyIHI9ZSYmZS5yZWFzb247cHVzaCgncHJvbWlzZTogJysoKHImJihyLm1lc3NhZ2V8fHIpKXx8Jz8nKSl9Y2F0Y2goXyl7fX0pOwogdmFyIFNUPVtdLGN1cj0nLScsUFJFVj0nJyxMQVNUPURhdGUubm93KCksU0xPVz0nJyxTTE9XTVM9MCxSQUY9MCxSSURYPTAsVUlEWD0wOwogdHJ5e1BSRVY9bG9jYWxTdG9yYWdlLmdldEl0ZW0oJ3lrX2RpYWdfcGF0aCcpfHwnJ31jYXRjaChfKXt9CiB2YXIgZD1udWxsOwogZnVuY3Rpb24gaW1wKGssdil7dHJ5e2Quc3R5bGUuc2V0UHJvcGVydHkoayx2LCdpbXBvcnRhbnQnKX1jYXRjaChfKXt9fQogZnVuY3Rpb24gbWsoKXsKICBpZihkKXJldHVybjsgZD1kb2N1bWVudC5jcmVhdGVFbGVtZW50KCdkaXYnKTsgZC5pZD0neWstZGlhZ2Jhcic7CiAgaW1wKCdwb3NpdGlvbicsJ2ZpeGVkJyk7aW1wKCd0b3AnLCcwJyk7aW1wKCdsZWZ0JywnMCcpO2ltcCgncmlnaHQnLCcwJyk7aW1wKCdib3R0b20nLCdhdXRvJyk7CiAgaW1wKCd6LWluZGV4JywnMjE0NzQ4MzY0NycpO2ltcCgncG9pbnRlci1ldmVudHMnLCdub25lJyk7aW1wKCdkaXNwbGF5JywnYmxvY2snKTsKICBpbXAoJ3Zpc2liaWxpdHknLCd2aXNpYmxlJyk7aW1wKCdvcGFjaXR5JywnMScpOwogIGltcCgnYmFja2dyb3VuZCcsJyMwMDAnKTtpbXAoJ2NvbG9yJywnI2ZmZicpO2ltcCgnZm9udCcsJzExcHgvMS4zMiBtb25vc3BhY2UnKTsKICBpbXAoJ2RpcmVjdGlvbicsJ2x0cicpO2ltcCgndGV4dC1hbGlnbicsJ2xlZnQnKTtpbXAoJ3BhZGRpbmcnLCc0cHggNnB4Jyk7CiAgaW1wKCdib3JkZXItYm90dG9tJywnMnB4IHNvbGlkICNmZmQxNjYnKTtpbXAoJ3doaXRlLXNwYWNlJywncHJlLXdyYXAnKTsKICBpbXAoJ3dvcmQtYnJlYWsnLCdicmVhay1hbGwnKTtpbXAoJ21heC1oZWlnaHQnLCc1MnZoJyk7aW1wKCdvdmVyZmxvdycsJ2hpZGRlbicpOwogIGQudGV4dENvbnRlbnQ9J0RJQUcgYjUxMyAtIHJlbW92ZSBiZWZvcmUgcHVibGlzaGluZ1xuc3RhcnRpbmcuLi4nOwogIHRyeXsoZG9jdW1lbnQuZG9jdW1lbnRFbGVtZW50fHxkb2N1bWVudC5ib2R5KS5hcHBlbmRDaGlsZChkKX1jYXRjaChfKXt9CiB9CiBmdW5jdGlvbiBsc3ooKXt0cnl7dmFyIG49MCxiPTA7Zm9yKHZhciBpPTA7aTxsb2NhbFN0b3JhZ2UubGVuZ3RoO2krKyl7dmFyIGs9bG9jYWxTdG9yYWdlLmtleShpKTtuKys7dmFyIHY9bG9jYWxTdG9yYWdlLmdldEl0ZW0oayk7Yis9KHY/di5sZW5ndGg6MCkrKGs/ay5sZW5ndGg6MCl9cmV0dXJuIG4rJ2svJytiKydiJ31jYXRjaChlKXtyZXR1cm4gJ0xTLUVSUid9fQogdmFyIGJlYXQ9MCx0YXBzPTAsbGFzdFQ9RGF0ZS5ub3coKSxnYXA9MDsKIHRyeXtkb2N1bWVudC5hZGRFdmVudExpc3RlbmVyKCdwb2ludGVyZG93bicsZnVuY3Rpb24oKXt0YXBzKyt9LHRydWUpfWNhdGNoKF8pe30KIHRyeXtkb2N1bWVudC5hZGRFdmVudExpc3RlbmVyKCd0b3VjaHN0YXJ0JyxmdW5jdGlvbigpe3RhcHMrK30sdHJ1ZSl9Y2F0Y2goXyl7fQogdmFyIEJOPVsnYXBwVmVyc2lvbicsJ3Jlc3RvcmVkJywnbWVkaWFTdGF0ZScsJ21lZGlhTWV0YScsJ21lZGlhQXJ0JywnbWVkaWFTdG9wJywnc2VjdGlvblZvbHVtZScsJ3NldFNlY3Rpb25Wb2x1bWUnLCdmb2xkU2VjdGlvblZvbHVtZScsJ3Bob25lVm9sdW1lJywncGhvbmVWb2x1bWVNYXgnLCdzZXRQaG9uZVZvbHVtZScsJ2ZpbGVEYXRlJywnZGJnR2V0JywnZGJnQ2xlYXInLCdyZXNjYW4nLCdtYW5hZ2VGb2xkZXJzJywnZm9sZGVyTW9kZScsJ2ZvbGRlcnNEb25lJywnZm9sZGVyc0NhbmNlbCcsJ29wZW5CYWNrdXAnLCdzYXZlQmFja3VwJywncXVyYW5QbGF5JywncmFkaW9QbGF5JywncmFkaW9TdG9wJywncmFkaW9Ub2dnbGUnLCdyYWRpb1NlZWsnLCdyYWRpb1NsZWVwJywncmFkaW9TbGVlcExlZnQnLCdyYWRpb1N0YXRlJywnc2hhcmUnLCdzaGFyZUFwaycsJ3VwZGF0ZUNoZWNrJywndXBkYXRlQ2hlY2tNYW51YWwnLCd1cGRhdGVJbnN0YWxsJywnYmF0U3RhdGUnLCdiYXRPcGVuJywnbm90aWZEb25lJywnc2V0Qm9vc3RlcicsJ2Rsb2cnLCdjbWREb25lJ107CiB2YXIgZm91bmQ9W107CiB3aW5kb3cuX195a1N0YWdlPWZ1bmN0aW9uKGMpewogIHRyeXsKICAgdmFyIHB2PWN1cixkdD1EYXRlLm5vdygpLUxBU1Q7IFNULnB1c2goU3RyaW5nKGMpKTsgY3VyPVN0cmluZyhjKTsgaWYoU1QubGVuZ3RoPjYwKVNULnNoaWZ0KCk7CiAgIGlmKGR0PlNMT1dNUyl7U0xPV01TPWR0O1NMT1c9cHZ9IExBU1Q9RGF0ZS5ub3coKTsKICAgaWYoY3VyPT09J3JlYWR5JyYmIVJJRFgpUklEWD1TVC5sZW5ndGg7IGlmKGN1cj09PSd1cGQxJyYmIVVJRFgpVUlEWD1TVC5sZW5ndGg7CiAgIHRyeXtsb2NhbFN0b3JhZ2Uuc2V0SXRlbSgneWtfZGlhZ19wYXRoJyxTVC5zbGljZSgtMjApLmpvaW4oJz4nKSl9Y2F0Y2goXyl7fQogICBpZihkKXt0cnl7ZC50ZXh0Q29udGVudD10eHQoKX1jYXRjaChfKXt9fQogIH1jYXRjaChfKXt9CiB9OwogZnVuY3Rpb24gdHh0KCl7CiAgdmFyIGVycnM9d2luZG93Ll9feWtFcnIsbGFzdD1lcnJzJiZlcnJzLmxlbmd0aD9lcnJzW2VycnMubGVuZ3RoLTFdOidub25lJzsKICB2YXIgd2VsPWRvY3VtZW50LmdldEVsZW1lbnRCeUlkKCd3ZWwnKSx1cGQ9ZG9jdW1lbnQuZ2V0RWxlbWVudEJ5SWQoJ3VwZCcpOwogIHZhciB2dj13aW5kb3cudmlzdWFsVmlld3BvcnQ7CiAgdmFyIHBhdGg9U1Quc2xpY2UoLTE4KS5qb2luKCc+Jyk7CiAgcmV0dXJuICdESUFHIGI1MTMgLSByZW1vdmUgYmVmb3JlIHB1Ymxpc2hpbmcgIGJlYXQgJytiZWF0KycgIGdhcCAnK2dhcCsnbXMgIHRhcHMgJyt0YXBzKydcbicKICAgKydzdDonK1NULmxlbmd0aCsnICBub3c6JytjdXIrJyAoKycrKERhdGUubm93KCktTEFTVCkrJ21zKSAgcmVhZHk6Jysod2luZG93LnlrUmVhZHk/J1lFUyc6J25vJykrJyAgZXJyczonKyhlcnJzP2VycnMubGVuZ3RoOjApKycgIHVwZDonKyh3aW5kb3cuX195a1VwZFNlZW4/MTowKSsnICBiOicrZm91bmQubGVuZ3RoKycgIGNoazonKyh3aW5kb3cuX195a0Noa3x8Jy0nKSsnXG4nCiAgICsncGF0aDonKyhwYXRofHwnLScpKydcbicKICAgKydwcmV2OicrKFBSRVZ8fCctJykrJ1xuJwogICArJ3Nsb3c6JysoU0xPVz8oU0xPVysnICcrU0xPV01TKydtcycpOictJykrJyAgcmFmOicrUkFGKycgIG9yZDpyZWFkeUAnK1JJRFgrJyB1cGRAJytVSURYKydcbicKICAgKyd3ZWw6Jysod2VsPyh3ZWwuaGlkZGVuPydoaWRkZW4nOidTSE9XTicpOidub25lJykrJyAgdXBkYm94OicrKHVwZD8odXBkLmhpZGRlbj8naGlkZGVuJzonU0hPV04nKTonbm9uZScpKycgIGxzOicrbHN6KCkrJ1xuJwogICArJ2VycjogJytsYXN0KydcbicKICAgKyd2aWV3OicraW5uZXJXaWR0aCsneCcraW5uZXJIZWlnaHQrJyB2djonKyh2dj8oTWF0aC5yb3VuZCh2di53aWR0aCkrJ3gnK01hdGgucm91bmQodnYuaGVpZ2h0KSsnIHMnK3Z2LnNjYWxlKTonbm8nKSsnXG4nCiAgICsndWE6ICcrbmF2aWdhdG9yLnVzZXJBZ2VudDsKIH0KIG1rKCk7CiB0cnl7CiAgaWYod2luZG93LllLKXsKICAgZm9yKHZhciBpPTA7aTxCTi5sZW5ndGg7aSsrKXsoZnVuY3Rpb24obil7CiAgICB0cnl7CiAgICAgdmFyIGY9d2luZG93LllLW25dOwogICAgIGlmKHR5cGVvZiBmIT09J2Z1bmN0aW9uJylyZXR1cm47CiAgICAgZm91bmQucHVzaChuKTsKICAgICB3aW5kb3cuWUtbbl09ZnVuY3Rpb24oKXsKICAgICAgdHJ5e3dpbmRvdy5fX3lrU3RhZ2UoJ2IrJytuKX1jYXRjaChfKXt9CiAgICAgIHZhciByOwogICAgICB0cnl7cj1mLmFwcGx5KHdpbmRvdy5ZSyxhcmd1bWVudHMpfQogICAgICBjYXRjaChlKXt0cnl7d2luZG93Ll9feWtTdGFnZSgnYiEnK24pfWNhdGNoKF8pe307dGhyb3cgZX0KICAgICAgdHJ5e3dpbmRvdy5fX3lrU3RhZ2UoJ2ItJytuKX1jYXRjaChfKXt9CiAgICAgIHJldHVybiByOwogICAgIH07CiAgICB9Y2F0Y2goXyl7fQogICB9KShCTltpXSl9CiAgfQogfWNhdGNoKF8pe30KIHRyeXsoZnVuY3Rpb24gcmFmKCl7UkFGKys7dHJ5e3JlcXVlc3RBbmltYXRpb25GcmFtZShyYWYpfWNhdGNoKF8pe319KSgpfWNhdGNoKF8pe30KIHRyeXt2YXIgX29mPXdpbmRvdy5mZXRjaDtpZih0eXBlb2YgX29mPT09J2Z1bmN0aW9uJyl7d2luZG93LmZldGNoPWZ1bmN0aW9uKHUpewogIHZhciBubT0nJzt0cnl7bm09U3RyaW5nKCh1JiZ1LnVybCl8fHUpLnNwbGl0KCc/JylbMF0uc3BsaXQoJy8nKS5wb3AoKS5zbGljZSgwLDI0KX1jYXRjaChfKXt9CiAgdHJ5e3dpbmRvdy5fX3lrU3RhZ2UoJ2YrJytubSl9Y2F0Y2goXyl7fQogIHZhciBwO3RyeXtwPV9vZi5hcHBseSh3aW5kb3csYXJndW1lbnRzKX1jYXRjaChlKXt0cnl7d2luZG93Ll9feWtTdGFnZSgnZiEnK25tKX1jYXRjaChfKXt9O3Rocm93IGV9CiAgdHJ5e3JldHVybiBwLnRoZW4oZnVuY3Rpb24ocil7dHJ5e3dpbmRvdy5fX3lrU3RhZ2UoJ2YtJytubSl9Y2F0Y2goXyl7fTtyZXR1cm4gcn0sZnVuY3Rpb24oZSl7dHJ5e3dpbmRvdy5fX3lrU3RhZ2UoJ2YhJytubSl9Y2F0Y2goXyl7fTt0aHJvdyBlfSl9Y2F0Y2goXyl7fQogIHJldHVybiBwCiB9fX1jYXRjaChfKXt9CiB0cnl7c2V0SW50ZXJ2YWwoZnVuY3Rpb24oKXt2YXIgbj1EYXRlLm5vdygpLGR0PW4tbGFzdFQ7aWYoZHQ+Z2FwKWdhcD1kdDtsYXN0VD1uO2JlYXQrKztpZighZCltaygpO3RyeXtkLnRleHRDb250ZW50PXR4dCgpfWNhdGNoKF8pe319LDI1MCl9Y2F0Y2goXyl7fQogdHJ5e3dpbmRvdy5fX3lrU3RhZ2UoJ2Jvb3QnKX1jYXRjaChfKXt9CiB0cnl7d2luZG93Ll9feWtEaWFnPWZ1bmN0aW9uKCl7cmV0dXJuIHR4dCgpfX1jYXRjaChfKXt9Cn0pKCk7PC9zY3JpcHQ+Cg==').decode('utf-8')
T=base64.b64decode('PHNjcmlwdCBpZD0ieWstc2hlZXRmYXN0LWpzIj4oZnVuY3Rpb24oKXsKIGlmKHdpbmRvdy5fX3lrU0YpcmV0dXJuOyB3aW5kb3cuX195a1NGPTE7CiB2YXIgTVM9MjUwOwogdmFyIHN0PWRvY3VtZW50LmNyZWF0ZUVsZW1lbnQoJ3N0eWxlJyk7IHN0LmlkPSd5ay1zaGVldGZhc3QtY3NzJzsKIHN0LnRleHRDb250ZW50PSdodG1sIGJvZHkgI3lrLXJlc2NhcmR7dHJhbnNpdGlvbjpub25lIWltcG9ydGFudH0nKwogICdodG1sW2RhdGEteWtzaGVldD0iMSJdIGJvZHkgI3QtcGxheT4uY2FyZDpudGgtY2hpbGQoMil7dHJhbnNpdGlvbjpub25lIWltcG9ydGFudH0nOwogZG9jdW1lbnQuaGVhZC5hcHBlbmRDaGlsZChzdCk7CiB2YXIgcGluPWRvY3VtZW50LmNyZWF0ZUVsZW1lbnQoJ3N0eWxlJyk7IHBpbi5pZD0neWstc2hlZXRmYXN0LXBpbic7IGRvY3VtZW50LmhlYWQuYXBwZW5kQ2hpbGQocGluKTsKIGZ1bmN0aW9uIHNoZWV0RWwoKXtyZXR1cm4gZG9jdW1lbnQuZ2V0RWxlbWVudEJ5SWQoJ3lrLXJlc2NhcmQnKX0KIGZ1bmN0aW9uIHFFbCgpe3ZhciBjPWRvY3VtZW50LnF1ZXJ5U2VsZWN0b3JBbGwoJyN0LXBsYXk+LmNhcmQnKTtyZXR1cm4gY1sxXXx8bnVsbH0KIGZ1bmN0aW9uIGxpYk9wZW4oKXt2YXIgbD1kb2N1bWVudC5nZXRFbGVtZW50QnlJZCgndC1saWInKTtyZXR1cm4gISEobCYmbC5jbGFzc0xpc3QuY29udGFpbnMoJ3lrLWJpZycpKX0KIGZ1bmN0aW9uIHFPcGVuKCl7dmFyIHE9cUVsKCk7cmV0dXJuICEhKHEmJnEuZGF0YXNldC5vcGVuPT09JzEnKX0KIGZ1bmN0aW9uIG51bSh2KXt2YXIgbj1wYXJzZUZsb2F0KHYpO3JldHVybiBpc0Zpbml0ZShuKT9uOm51bGx9CiBmdW5jdGlvbiBzbmFwKGVsKXtpZighZWwpcmV0dXJuIG51bGw7dmFyIHQ9bnVtKGVsLnN0eWxlLnRvcCksaD1udW0oZWwuc3R5bGUuaGVpZ2h0KTtyZXR1cm4gKHQ9PT1udWxsfHxoPT09bnVsbCk/bnVsbDp7dG9wOnQsaDpofX0KIHZhciBTPXtsaWI6e3ByZXY6bnVsbCxjdXI6bnVsbCxjbHM6J3lrLWFuaW0nLHNlbDonI3lrLXJlc2NhcmQnfSxxOntwcmV2Om51bGwsY3VyOm51bGwsY2xzOid5ay1xYW5pbScsc2VsOicjdC1wbGF5Pi5jYXJkOm50aC1jaGlsZCgyKSd9fTsKIGZ1bmN0aW9uIGNhbkFuaW0oZWwpe3JldHVybiAhIShlbCYmZWwuYW5pbWF0ZSYmZWwuYW5pbWF0ZS5jYWxsKX0KIGZ1bmN0aW9uIHJlc2V0KGVsLHMpe2lmKHMuY3VyKXt0cnl7cy5jdXIuY2FuY2VsKCl9Y2F0Y2goXyl7fXMuY3VyPW51bGx9CiAgZWwuc3R5bGUudHJhbnNmb3JtPScnO2VsLnN0eWxlLmNsaXBQYXRoPScnO2RvY3VtZW50LmRvY3VtZW50RWxlbWVudC5jbGFzc0xpc3QucmVtb3ZlKHMuY2xzKTtwaW4udGV4dENvbnRlbnQ9Jyd9CiBmdW5jdGlvbiBzdGVwKGVsLHMsb3Blbil7CiAgdmFyIG5vdz1zbmFwKGVsKTsgaWYoIW5vdylyZXR1cm47CiAgaWYoIXMucHJldil7cy5wcmV2PW5vdztyZXR1cm59CiAgaWYobm93LnRvcD09PXMucHJldi50b3AmJm5vdy5oPT09cy5wcmV2LmgpcmV0dXJuOwogIHZhciBwPXMucHJldjsgcy5wcmV2PW5vdzsKICB2YXIgRD1NYXRoLmFicyhNYXRoLnJvdW5kKHAudG9wLW5vdy50b3ApKTsgaWYoIUQpcmV0dXJuOwogIGlmKCFjYW5BbmltKGVsKSlyZXR1cm47CiAgcmVzZXQoZWwscyk7CiAgZWwuc3R5bGUudHJhbnNpdGlvbj0nbm9uZSc7CiAgaWYob3Blbil7CiAgIGVsLnN0eWxlLnRyYW5zZm9ybT0ndHJhbnNsYXRlWSgnK0QrJ3B4KSc7ZWwuc3R5bGUuY2xpcFBhdGg9J2luc2V0KDBweCAwcHggJytEKydweCAwcHgpJztlbC5vZmZzZXRIZWlnaHQ7CiAgIHMuY3VyPWVsLmFuaW1hdGUoW3t0cmFuc2Zvcm06J3RyYW5zbGF0ZVkoJytEKydweCknLGNsaXBQYXRoOidpbnNldCgwcHggMHB4ICcrRCsncHggMHB4KSd9LHt0cmFuc2Zvcm06J25vbmUnLGNsaXBQYXRoOidpbnNldCgwcHggMHB4IDBweCAwcHgpJ31dLHtkdXJhdGlvbjpNUyxlYXNpbmc6J2Vhc2UnfSk7CiAgIHMuY3VyLm9uZmluaXNoPWZ1bmN0aW9uKCl7cy5jdXI9bnVsbDtlbC5zdHlsZS50cmFuc2Zvcm09Jyc7ZWwuc3R5bGUuY2xpcFBhdGg9Jyd9OwogIH1lbHNlewogICBwaW4udGV4dENvbnRlbnQ9J2h0bWwuJytzLmNscysnICcrcy5zZWwrJ3t0b3A6JytNYXRoLnJvdW5kKHAudG9wKSsncHghaW1wb3J0YW50O2hlaWdodDonK01hdGgucm91bmQocC5oKSsncHghaW1wb3J0YW50O3RyYW5zaXRpb246bm9uZSFpbXBvcnRhbnR9JzsKICAgZG9jdW1lbnQuZG9jdW1lbnRFbGVtZW50LmNsYXNzTGlzdC5hZGQocy5jbHMpOwogICBlbC5zdHlsZS50cmFuc2Zvcm09J25vbmUnO2VsLnN0eWxlLmNsaXBQYXRoPSdub25lJztlbC5vZmZzZXRIZWlnaHQ7CiAgIHMuY3VyPWVsLmFuaW1hdGUoW3t0cmFuc2Zvcm06J25vbmUnLGNsaXBQYXRoOidpbnNldCgwcHggMHB4IDBweCAwcHgpJ30se3RyYW5zZm9ybTondHJhbnNsYXRlWSgnK0QrJ3B4KScsY2xpcFBhdGg6J2luc2V0KDBweCAwcHggJytEKydweCAwcHgpJ31dLHtkdXJhdGlvbjpNUyxlYXNpbmc6J2Vhc2UnfSk7CiAgIHMuY3VyLm9uZmluaXNoPWZ1bmN0aW9uKCl7cy5jdXI9bnVsbDtlbC5zdHlsZS50cmFuc2Zvcm09Jyc7ZWwuc3R5bGUuY2xpcFBhdGg9Jyc7CiAgICBkb2N1bWVudC5kb2N1bWVudEVsZW1lbnQuY2xhc3NMaXN0LnJlbW92ZShzLmNscyk7cGluLnRleHRDb250ZW50PScnOwogICAgZWwuc3R5bGUudG9wPU1hdGgucm91bmQobm93LnRvcCkrJ3B4JztlbC5zdHlsZS5oZWlnaHQ9TWF0aC5yb3VuZChub3cuaCkrJ3B4J307CiAgfQogfQogc2V0SW50ZXJ2YWwoZnVuY3Rpb24oKXsKICBpZighUy5saWIucHJldil7dmFyIGE9c25hcChzaGVldEVsKCkpO2lmKGEmJiFsaWJPcGVuKCkpUy5saWIucHJldj1hfQogIGlmKCFTLnEucHJldil7dmFyIGI9c25hcChxRWwoKSk7aWYoYiYmIXFPcGVuKCkpUy5xLnByZXY9Yn0KIH0sMTIwKTsKIG5ldyBNdXRhdGlvbk9ic2VydmVyKGZ1bmN0aW9uKHJlY3MpewogIGZvcih2YXIgaT0wO2k8cmVjcy5sZW5ndGg7aSsrKXsKICAgdmFyIHQ9cmVjc1tpXS50YXJnZXQ7CiAgIGlmKCF0fHwhdC5nZXRBdHRyaWJ1dGUpY29udGludWU7CiAgIGlmKHQuaWQ9PT0ndC1saWInKXtzdGVwKHNoZWV0RWwoKSxTLmxpYixsaWJPcGVuKCkpO2NvbnRpbnVlfQogICBpZih0LmRhdGFzZXQmJidvcGVuJyBpbiB0LmRhdGFzZXQmJnQucGFyZW50Tm9kZSYmdC5wYXJlbnROb2RlLmlkPT09J3QtcGxheScpe3N0ZXAodCxTLnEscU9wZW4oKSl9CiAgfQogfSkub2JzZXJ2ZShkb2N1bWVudC5ib2R5LHthdHRyaWJ1dGVzOnRydWUsc3VidHJlZTp0cnVlLGF0dHJpYnV0ZUZpbHRlcjpbJ2NsYXNzJywnZGF0YS1vcGVuJ119KTsKfSkoKTs8L3NjcmlwdD4KPHN0eWxlIGlkPSJ5ay1kaWFnLWNzcyI+Cmh0bWwgYm9keSAjd2Vse3RvcDowIWltcG9ydGFudDtsZWZ0OjAhaW1wb3J0YW50O3JpZ2h0OjAhaW1wb3J0YW50O2JvdHRvbTowIWltcG9ydGFudDt6LWluZGV4OjkwIWltcG9ydGFudH0KPC9zdHlsZT4KPHNjcmlwdCBpZD0ieWstZGlhZy13ZWwiPihmdW5jdGlvbigpewogdHJ5ewogIHZhciB3PWRvY3VtZW50LmdldEVsZW1lbnRCeUlkKCd3ZWwnKSxib3g9dyYmdy5xdWVyeVNlbGVjdG9yKCcud2JveCcpOwogIGlmKCF3fHwhYm94KXJldHVybjsKICBmdW5jdGlvbiBjbG9zZShlKXt0cnl7aWYoZSYmZS5jYW5jZWxhYmxlKWUucHJldmVudERlZmF1bHQoKX1jYXRjaChfKXt9dHJ5e3cuaGlkZGVuPXRydWV9Y2F0Y2goXyl7fX0KICBbJ2NsaWNrJywncG9pbnRlcnVwJywndG91Y2hlbmQnXS5mb3JFYWNoKGZ1bmN0aW9uKHQpe2JveC5hZGRFdmVudExpc3RlbmVyKHQsY2xvc2UsdHJ1ZSl9KTsKICB2YXIgYj1kb2N1bWVudC5nZXRFbGVtZW50QnlJZCgnd29rJyk7CiAgaWYoYil7WydjbGljaycsJ3BvaW50ZXJ1cCcsJ3RvdWNoZW5kJ10uZm9yRWFjaChmdW5jdGlvbih0KXtiLmFkZEV2ZW50TGlzdGVuZXIodCxjbG9zZSx0cnVlKX0pfQogIHcuaGlkZGVuPWZhbHNlOwogfWNhdGNoKF8pe30KfSkoKTs8L3NjcmlwdD4KPHNjcmlwdCBpZD0ieWstZGlhZy11cGQiPihmdW5jdGlvbigpewogdHJ5ewogIGlmKCF3aW5kb3cueWtVcGRhdGVBdmFpbGFibGV8fHdpbmRvdy5fX3lrVXBkSG9va2VkKXJldHVybjsKICB2YXIgZj13aW5kb3cueWtVcGRhdGVBdmFpbGFibGU7IHdpbmRvdy5fX3lrVXBkSG9va2VkPTE7CiAgd2luZG93LnlrVXBkYXRlQXZhaWxhYmxlPWZ1bmN0aW9uKGkpe3RyeXt3aW5kb3cuX195a1VwZFNlZW49MX1jYXRjaChfKXt9O3JldHVybiBmLmFwcGx5KHRoaXMsYXJndW1lbnRzKX07CiB9Y2F0Y2goXyl7fQp9KSgpOzwvc2NyaXB0Pgo=').decode('utf-8')
UP=base64.b64decode('PHNjcmlwdCBpZD0ieWstdXBkY2hlY2stanMiPihmdW5jdGlvbigpewogaWYod2luZG93Ll9feWtVcGRCb290KXJldHVybjsgd2luZG93Ll9feWtVcGRCb290PTE7CiBmdW5jdGlvbiBfX3lrVXBkQm9vdCgpewogIHRyeXsKICAgX195a1N0YWdlKCd1cGQxJyk7CmNvbnN0ICQ9aWQ9PmRvY3VtZW50LmdldEVsZW1lbnRCeUlkKGlkKSxlbj0oKT0+e3RyeXtyZXR1cm4gbGFuZz09PSdlbid9Y2F0Y2goXyl7cmV0dXJuIGRvY3VtZW50LmRvY3VtZW50RWxlbWVudC5sYW5nPT09J2VuJ319LFQ9KGEsZSk9PmVuKCk/ZTphOwpsZXQgY3VyPW51bGwsYnVzeT1mYWxzZSxwZW5kaW5nPWZhbHNlOwp2YXIgX19kb25lPWZhbHNlLF9fdG1yPW51bGw7CmZ1bmN0aW9uIF9fZmluKGgpe2lmKF9fZG9uZSlyZXR1cm47X19kb25lPXRydWU7dHJ5e2NsZWFyVGltZW91dChfX3Rtcil9Y2F0Y2goXyl7fTt0cnl7d2luZG93Ll9feWtDaGs9aH1jYXRjaChfKXt9O3RyeXtfX3lrU3RhZ2UoJ2NoazonK2gpfWNhdGNoKF8pe319CmZ1bmN0aW9uIHRyeVNob3coKXtjb25zdCB3PSQoJ3dlbCcpO2lmKHBlbmRpbmcmJighd3x8dy5oaWRkZW4pKXtwZW5kaW5nPWZhbHNlOyQoJ3VwZCcpLmhpZGRlbj1mYWxzZX19CmlmKCQoJ3dlbCcpKW5ldyBNdXRhdGlvbk9ic2VydmVyKHRyeVNob3cpLm9ic2VydmUoJCgnd2VsJykse2F0dHJpYnV0ZXM6dHJ1ZSxhdHRyaWJ1dGVGaWx0ZXI6WydoaWRkZW4nLCdzdHlsZScsJ2NsYXNzJ119KTsKZnVuY3Rpb24gc2V0TXNnKHQpe2NvbnN0IG09JCgndXBkLW1zZycpO20udGV4dENvbnRlbnQ9dHx8Jyc7bS5oaWRkZW49IXR9CmZ1bmN0aW9uIHNldEJhcihwKXtjb25zdCBiPSQoJ3VwZC1iYXInKTtiLmhpZGRlbj1wPT1udWxsO2lmKHAhPW51bGwpYi5maXJzdEVsZW1lbnRDaGlsZC5zdHlsZS53aWR0aD1NYXRoLm1heCgwLE1hdGgubWluKDEwMCxwKSkrJyUnfQpmdW5jdGlvbiByZW5kZXIoKXsKICQoJ3VwZC10aXRsZScpLnRleHRDb250ZW50PVQoJ9iq2K3Yr9mK2Ksg2KzYr9mK2K8nLCdOZXcgdXBkYXRlJyk7CiAkKCd1cGQtc3ViJykudGV4dENvbnRlbnQ9Y3VyP1QoJ9in2YTYpdi12K/Yp9ixICcrY3VyLnZlcnNpb25OYW1lKycg2KzYp9mH2LIg2YTZhNiq2YbYstmK2YQuJywnVmVyc2lvbiAnK2N1ci52ZXJzaW9uTmFtZSsnIGlzIHJlYWR5IHRvIGRvd25sb2FkLicpOicnOwogY29uc3QgdWw9JCgndXBkLW5vdGVzJyk7dWwudGV4dENvbnRlbnQ9Jyc7CiBjb25zdCBub3Rlcz1jdXImJihlbigpPyhjdXIubm90ZXNFbnx8Y3VyLm5vdGVzKTooY3VyLm5vdGVzfHxjdXIubm90ZXNFbikpOwogKEFycmF5LmlzQXJyYXkobm90ZXMpP25vdGVzOm5vdGVzP1tub3Rlc106W10pLnNsaWNlKDAsNikuZm9yRWFjaChuPT57Y29uc3QgbGk9ZG9jdW1lbnQuY3JlYXRlRWxlbWVudCgnbGknKTtsaS50ZXh0Q29udGVudD1TdHJpbmcobik7dWwuYXBwZW5kQ2hpbGQobGkpfSk7CiAkKCd1cGQtZ28nKS50ZXh0Q29udGVudD1idXN5P1QoJ9is2KfYsSDYp9mE2KrZhtiy2YrZhCcsJ0Rvd25sb2FkaW5nJyk6VCgn2KrYrdiv2YrYqycsJ1VwZGF0ZScpOyQoJ3VwZC1nbycpLmRpc2FibGVkPWJ1c3k7CiAkKCd1cGQtbGF0ZXInKS50ZXh0Q29udGVudD1UKCfZhNin2K3ZgtmL2KcnLCdMYXRlcicpOyQoJ3VwZC1sYXRlcicpLmRpc2FibGVkPWJ1c3k7Cn0Kd2luZG93LnlrVXBkYXRlQXZhaWxhYmxlPWZ1bmN0aW9uKGluZm8pe3RyeXt3aW5kb3cuX195a1VwZFNlZW49MX1jYXRjaChfKXt9CiBpZih3aW5kb3cuX195a0Noaz09PSd0aW1lb3V0Jyl7dHJ5e19feWtTdGFnZSgnY2hrOmxhdGUnKX1jYXRjaChfKXt9O3JldHVybn0KIF9fZmluKCdkb25lJyk7CiB0cnl7Y3VyPXR5cGVvZiBpbmZvPT09J3N0cmluZyc/SlNPTi5wYXJzZShpbmZvKTppbmZvfWNhdGNoKF8pe3JldHVybn0KIGlmKCFjdXJ8fCFjdXIudmVyc2lvbkNvZGUpcmV0dXJuO2J1c3k9ZmFsc2U7c2V0QmFyKG51bGwpO3NldE1zZygnJyk7cmVuZGVyKCk7cGVuZGluZz10cnVlO3RyeVNob3coKTtpZihtYW51YWwpe21hbnVhbD1mYWxzZTskKCd1cGRjaGsnKS5kaXNhYmxlZD1mYWxzZTtzdChUKCfZgdmK2Ycg2KXYtdiv2KfYsSDYrNiv2YrYrzogJytjdXIudmVyc2lvbk5hbWUsJ05ldyB2ZXJzaW9uIGF2YWlsYWJsZTogJytjdXIudmVyc2lvbk5hbWUpKX19Owp3aW5kb3cueWtVcGRhdGVQcm9ncmVzcz1mdW5jdGlvbihwKXtidXN5PXRydWU7cmVuZGVyKCk7c2V0QmFyKHApO3NldE1zZyhUKCfYrNin2LEg2KrZhtiy2YrZhCDYp9mE2KrYrdiv2YrYqy4uLiAnK01hdGgucm91bmQocCkrJyUnLCdEb3dubG9hZGluZyB1cGRhdGUuLi4gJytNYXRoLnJvdW5kKHApKyclJykpfTsKd2luZG93LnlrVXBkYXRlU3RhdGU9ZnVuY3Rpb24oc3QpewogaWYoc3Q9PT0ncGVybWlzc2lvbicpe2J1c3k9ZmFsc2U7cmVuZGVyKCk7c2V0QmFyKG51bGwpO3NldE1zZyhUKCfYp9iz2YXYrSDZhNmAIFlvdVNhS2luRyDYqNiq2KvYqNmK2Kog2KfZhNiq2LfYqNmK2YLYp9iqINmF2YYg2KfZhNil2LnYr9in2K/Yp9iq2Iwg2KvZhSDYp9ix2KzYuSDZiNin2LbYuti3INiq2K3Yr9mK2KsuJywnQWxsb3cgWW91U2FLaW5HIHRvIGluc3RhbGwgYXBwcyBpbiBTZXR0aW5ncywgdGhlbiBjb21lIGJhY2sgYW5kIHRhcCBVcGRhdGUuJykpfQogZWxzZSBpZihzdD09PSdpbnN0YWxsaW5nJyl7YnVzeT1mYWxzZTtyZW5kZXIoKTtzZXRCYXIoMTAwKTtzZXRNc2coVCgn2YjYp9mB2YIg2LnZhNmJINin2YTYqtir2KjZitiqINmB2Yog2LTYp9i02Kkg2KPZhtiv2LHZiNmK2K8uJywnQ29uZmlybSB0aGUgaW5zdGFsbCBvbiB0aGUgQW5kcm9pZCBzY3JlZW4uJykpfQogZWxzZXtidXN5PWZhbHNlO3JlbmRlcigpO3NldEJhcihudWxsKTtzZXRNc2coVCgn2YHYtNmEINin2YTYqtit2K/ZitirLiDYrNix2ZHYqCDYqtin2YbZiiDYqNi52K8g2LTZiNmK2KkuJywnVXBkYXRlIGZhaWxlZC4gVHJ5IGFnYWluIGluIGEgbW9tZW50LicpKX19OwokKCd1cGQtZ28nKS5vbmNsaWNrPSgpPT57aWYoIWN1cnx8YnVzeXx8IXdpbmRvdy5ZS3x8IVlLLnVwZGF0ZUluc3RhbGwpcmV0dXJuO2J1c3k9dHJ1ZTtyZW5kZXIoKTtzZXRNc2coVCgn2KzYp9ixINin2YTYqNiv2KEuLi4nLCdTdGFydGluZy4uLicpKTt0cnl7WUsudXBkYXRlSW5zdGFsbChTdHJpbmcoY3VyLnVybHx8JycpLFN0cmluZyhjdXIuc2hhMjU2fHwnJyksTnVtYmVyKGN1ci52ZXJzaW9uQ29kZSkpfWNhdGNoKF8pe3dpbmRvdy55a1VwZGF0ZVN0YXRlKCdmYWlsZWQnKX19OwokKCd1cGQtbGF0ZXInKS5vbmNsaWNrPSgpPT57JCgndXBkJykuaGlkZGVuPXRydWV9OwpsZXQgbWFudWFsPWZhbHNlO19feWtTdGFnZSgndXBkMicpOwp0cnl7aWYod2luZG93LllLJiZZSy5hcHBWZXJzaW9uKXtjb25zdCB2PVN0cmluZyhZSy5hcHBWZXJzaW9uKCl8fCcnKTtpZih2KSQoJ3VwZHZlcicpLnRleHRDb250ZW50PXZ9fWNhdGNoKF8pe30KX195a1N0YWdlKCd1cGQzJyk7CgpmdW5jdGlvbiBzdCh0KXtjb25zdCBwPSQoJ3VwZHN0Jyk7cC50ZXh0Q29udGVudD10fHwnJztwLmhpZGRlbj0hdH0Kd2luZG93LnlrVXBkYXRlQ2hlY2tlZD1mdW5jdGlvbihyKXtpZih3aW5kb3cuX195a0NoayE9PSd0aW1lb3V0JylfX2ZpbignZG9uZScpO21hbnVhbD1mYWxzZTskKCd1cGRjaGsnKS5kaXNhYmxlZD1mYWxzZTsKIHN0KHI9PT0nbGF0ZXN0Jz9UKCfYo9mG2Kog2LnZhNmJINii2K7YsSDYpdi12K/Yp9ixLicsJ1lvdSBoYXZlIHRoZSBsYXRlc3QgdmVyc2lvbi4nKTpUKCfZhdi52LHZgdiq2LQg2KPYqtij2YPYryDZhdmGINin2YTYqtit2K/Zitir2KfYqi4g2KfYqtij2YPYryDZhdmGINin2YTYpdmG2KrYsdmG2Kog2YjYrNix2ZHYqCDYqtin2YbZii4nLCdDb3VsZCBub3QgY2hlY2sgZm9yIHVwZGF0ZXMuIENoZWNrIHlvdXIgY29ubmVjdGlvbiBhbmQgdHJ5IGFnYWluLicpKX07CiQoJ3VwZGNoaycpLm9uY2xpY2s9KCk9PntpZighd2luZG93LllLfHwhWUsudXBkYXRlQ2hlY2tNYW51YWwpe3N0KFQoJ9in2YTYqNit2Ksg2LnZhiDYqtit2K/ZitirINmF2KrYp9itINiv2KfYrtmEINiq2LfYqNmK2YIg2KfZhNij2YbYr9ix2YjZitivINmB2YLYty4nLCdDaGVja2luZyBmb3IgdXBkYXRlcyB3b3JrcyBpbnNpZGUgdGhlIEFuZHJvaWQgYXBwIG9ubHkuJykpO3JldHVybn0KIG1hbnVhbD10cnVlOyQoJ3VwZGNoaycpLmRpc2FibGVkPXRydWU7c3QoVCgn2KzYp9ixINin2YTYqNit2KsuLi4nLCdDaGVja2luZy4uLicpKTt0cnl7WUsudXBkYXRlQ2hlY2tNYW51YWwoKX1jYXRjaChfKXt3aW5kb3cueWtVcGRhdGVDaGVja2VkKCdlcnJvcicpfX07Cl9feWtTdGFnZSgndXBkNCcpOwpfX3Rtcj1zZXRUaW1lb3V0KGZ1bmN0aW9uKCl7X19maW4oJ3RpbWVvdXQnKX0sNTAwMCk7CmlmKHdpbmRvdy5ZSyYmWUsudXBkYXRlQ2hlY2spe3RyeXtfX3lrU3RhZ2UoJ3VwZGMnKTtZSy51cGRhdGVDaGVjaygpO19feWtTdGFnZSgndXBkYzwnKX1jYXRjaChfKXtfX2ZpbignZXJyb3InKX19CmVsc2UgX19maW4oJ29mZicpOwpfX3lrU3RhZ2UoJ3VwZDUnKTsKICB9Y2F0Y2goZSl7dHJ5e3dpbmRvdy5fX3lrRXJyLnB1c2goJ3VwZC1ibG9jazogJysoZSYmKGUubWVzc2FnZXx8ZSkpKX1jYXRjaChfKXt9O3RyeXtfX2ZpbignZXJyb3InKX1jYXRjaChfKXt9O3RyeXtfX3lrU3RhZ2UoJ3VwZCEnKX1jYXRjaChfKXt9fQogfQogdmFyIF9fbj0wOwogZnVuY3Rpb24gX193YWl0KCl7CiAgX19uKys7CiAgdmFyIG9rPWZhbHNlO3RyeXtvaz0hIXdpbmRvdy55a1JlYWR5fWNhdGNoKF8pe30KICBpZihvayl7dHJ5e19feWtTdGFnZSgndXBkMCcpfWNhdGNoKF8pe307c2V0VGltZW91dChfX3lrVXBkQm9vdCwxNTAwKTtyZXR1cm59CiAgaWYoX19uPjE1MCl7dHJ5e3dpbmRvdy5fX3lrQ2hrPSdvZmYnfWNhdGNoKF8pe307dHJ5e19feWtTdGFnZSgnY2hrOm9mZicpfWNhdGNoKF8pe307cmV0dXJufQogIHNldFRpbWVvdXQoX193YWl0LDEwMCk7CiB9CiBzZXRUaW1lb3V0KF9fd2FpdCwxMDApOwp9KSgpOzwvc2NyaXB0Pg==').decode('utf-8')
START='<script>\n(function(){\nconst $=id=>document.getElementById(id),en='
END='setTimeout(()=>{try{YK.updateCheck()}catch(_){}},4000);\n})();\n</script>'
i=s.find(START); assert i>0 and s.count(START)==1,'upd start'
j=s.find(END); assert j>i and s.count(END)==1,'upd end'
s=s[:i]+UP+s[j+len(END):]
REP=[
 ("let base=null,cmp,mk,lim,recD,rec,rch=[],lm=null,shown=100,lk='',st=ls0('yk-st')||{},eqs=ls0('yk-eqs')||{};",
  "let base=null,cmp,mk,lim,recD,rec,rch=[],lm=null,shown=100,lk='',st=ls0('yk-st')||{},eqs=ls0('yk-eqs')||{};__ykStage('help');"),
 ("document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{",
  "__ykStage('tabs');document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{"),
 ("setLang(lang);",
  "setLang(lang);__ykStage('lang');"),
 ("if(!ls0('yk-wel')){$('wel').hidden=false;ls('yk-wel',1)}",
  "if(!ls0('yk-wel')){$('wel').hidden=false;ls('yk-wel',1)}__ykStage('wels');"),
 ("$('wok').onclick=()=>{$('wel').hidden=true};",
  "$('wok').onclick=()=>{$('wel').hidden=true};__ykStage('welh');"),
 ("walk(document.body);\n(function init(){",
  "__ykStage('wkin');walk(document.body);__ykStage('wkout');\n(function init(){__ykStage('init');"),
 ("const t=ls('yk-th')||{};theme(t.c||gbc,t.m||'',t.g);",
  "const t=ls('yk-th')||{};theme(t.c||gbc,t.m||'',t.g);__ykStage('theme');"),
 ("dbop('getAll').then(",
  "__ykStage('dbin');dbop('getAll').then("),
 (".then(async r=>{",
  ".then(async r=>{__ykStage('dbout');"),
 ("await cleanLib();renderLib();resumeLast();fixTags()",
  "__ykStage('cln');await cleanLib();__ykStage('rnd');renderLib();__ykStage('res');resumeLast();__ykStage('fix');fixTags();__ykStage('fixout')"),
 (".finally(()=>{window.ykReady=true;",
  ".finally(()=>{__ykStage('ready');window.ykReady=true;"),
]
for old,new in REP:
    assert s.count(old)==1, 'anchor: '+old[:40]
    s=s.replace(old,new,1)
LF='setInterval(lf,300);lf();'
assert s.count(LF)==1,'lf anchor'
s=s.replace(LF,"__ykStage('lf1');setInterval(function(){if(!window.__lfT){window.__lfT=1;__ykStage('lf-tick')}lf()},300);lf();__ykStage('lf2');",1)
a=s.find('<head>'); assert a>0,'no head'
bb=s.find('>',a)+1
s=s[:bb]+H+s[bb:]
k=s.rfind('</body>'); assert k>0,'no body end'
s=s[:k]+T+'\n'+s[k:]
SKIP={'yk-diag-head','yk-sheetfast-js','yk-diag-wel','yk-diag-upd','yk-updcheck-js'}
ins=[];n=0
for m in re.finditer(r'<script([^>]*)>',s):
    at=m.group(1)
    if 'src=' in at: continue
    mid=re.search(r'id="([^"]+)"',at)
    if mid and mid.group(1) in SKIP: continue
    n+=1
    ins.append((m.end(),"__ykStage('s%d');"%n))
for pos,txt in reversed(ins):
    s=s[:pos]+txt+s[pos:]
assert n>=40,'block count %d'%n
open(p,'w',encoding='utf-8').write(s)
print('DIAG b513 injected size',len(s),'blocks',n,'stage calls',s.count('__ykStage('))

# ---- sheets: library close + queue shake (Test only) ----
import io as _io
_p = 'src/app/src/main/assets/www/index.html'
_s = _io.open(_p, encoding='utf-8').read()
_OLD_HID = "var hid=r.hidden||r.style.display==='none';"
_NEW_HID = "var hid=!l||l.hidden||l.style.display==='none';"
assert _s.count(_OLD_HID) == 1, 'library hide line not found exactly once'
_s = _s.replace(_OLD_HID, _NEW_HID)
_NEW_SF = r"""<script id="yk-sheetfast-js">(function(){
 if(window.__ykSF)return; window.__ykSF=1;
 var MS=250,MSQ=210; /* library 221px/250ms=0.884 px/ms; queue 185px/210ms=0.881 px/ms */
 var st=document.createElement('style'); st.id='yk-sheetfast-css';
 st.textContent='html[data-yklibsheet="1"] #yk-rescard{transition:top '+MS+'ms ease}';
 document.head.appendChild(st);
 function sheetEl(){return document.getElementById('yk-rescard')}
 function qEl(){var c=document.querySelectorAll('#t-play>.card');return c[1]||null}
 var dragging=false;
 /* both sheets: bottom glued to the nav bar, only the top edge moves */
 function glue(el){
  var nav=document.querySelector('nav'); if(!el||!nav)return;
  var nh=Math.round(nav.getBoundingClientRect().height); if(!nh)return;
  var qfixed=(el===qEl())?(document.documentElement.dataset.yksheet==='1'&&getComputedStyle(el).position==='fixed'):true;
  if(!qfixed){
   if(el.__ykGlued){['bottom','height','max-height','margin-bottom'].forEach(function(k){if(el.style.getPropertyPriority(k)==='important')el.style.removeProperty(k)});var cv=el.style.getPropertyValue('transition');if(cv==='top '+MS+'ms ease'||cv==='top '+MSQ+'ms ease')el.style.removeProperty('transition');el.__ykGlued=0}
   return;
  }
  el.__ykGlued=1;
  var ms=(el===qEl())?MSQ:MS;
  var tr=dragging?'none':('top '+ms+'ms ease');
  if(el.style.getPropertyValue('transition')!==tr||el.style.getPropertyPriority('transition')){el.style.setProperty('transition',tr)}
  var want=[['bottom',nh+'px'],['height','auto'],['max-height','none'],['margin-bottom','0px']];
  for(var i=0;i<want.length;i++){
   var k=want[i][0],v=want[i][1];
   if(el.style.getPropertyValue(k)!==v||el.style.getPropertyPriority(k)!=='important'){el.style.setProperty(k,v,'important')}
  }
 }
 function glueAll(){glue(sheetEl());glue(qEl())}
 function watch(el){if(!el||el.__ykW)return;el.__ykW=1;new MutationObserver(function(){glue(el)}).observe(el,{attributes:true,attributeFilter:['style']});glue(el)}
 function attach(){watch(sheetEl());watch(qEl())}
 setInterval(attach,200);attach();
 addEventListener('resize',glueAll);
 function isHandle(e){var t=e&&e.target;return !!(t&&t.closest&&(t.closest('#yk-qhandle')||t.closest('#qh')))}
 document.addEventListener('pointerdown',function(e){if(!isHandle(e))return;dragging=true;glue(qEl())},true);
 document.addEventListener('pointerup',function(){if(!dragging)return;dragging=false;glue(qEl())},true);
 document.addEventListener('pointercancel',function(){if(!dragging)return;dragging=false;glue(qEl())},true);
 /* yk-qback: same reset as the library - leave the tab and the sheet goes back to its default place */
 var tp=document.getElementById('t-play'),wasVis=false;
 function tpVis(){return !!tp&&!tp.hidden&&getComputedStyle(tp).display!=='none'}
 function back(){
  if(!tp)return;
  var v=tpVis();
  if(wasVis&&!v){var q=qEl();if(q&&q.dataset.open==='1'&&window.ykSheet)window.ykSheet(0)}
  wasVis=v;
 }
 new MutationObserver(back).observe(tp,{attributes:true,attributeFilter:['hidden','style','class']});
 setInterval(back,300);back();
 /* yk-libback: the library closes the moment its tab comes back, before the first frame is painted */
 var lp=document.getElementById('t-lib');
 function libBack(){
  if(!lp||lp.hidden)return;
  var r=sheetEl(),h=document.getElementById('yk-lhandle');
  if(!r||!h||!lp.classList.contains('yk-big'))return;
  r.style.setProperty('transition','none','important');
  var o={bubbles:true,cancelable:true,clientY:500,clientX:100,pointerId:1,pointerType:'touch',isPrimary:true};
  try{h.dispatchEvent(new PointerEvent('pointerdown',o));h.dispatchEvent(new PointerEvent('pointerup',o))}catch(_){}
  if(lp.classList.contains('yk-big'))lp.classList.remove('yk-big');
  r.offsetHeight;
  r.style.setProperty('transition','top '+MS+'ms ease');
 }
 if(lp)new MutationObserver(libBack).observe(lp,{attributes:true,attributeFilter:['hidden']});
})();</script>"""
_A = _s.find('<script id="yk-sheetfast-js">')
_B = _s.find('</script>', _A) + 9
assert _A > 0 and _B > _A, 'sheetfast block not found'
assert 'yk-qanim' in _s[_A:_B], 'unexpected sheetfast block'
_s = _s[:_A] + _NEW_SF + _s[_B:]
assert 'var hid=!l||l.hidden' in _s
assert 'function glue' in _s[_A:_B] and 'margin-bottom' in _s[_A:_B], 'sheet glue missing'
assert 'el.animate' not in _s[_A:_B], 'transform animation still present'
assert 'yk-qanim' not in _s[_A:_B], 'queue transform still present'
assert 'yk-qback' in _s[_A:_B], 'queue tab-leave reset missing'
assert 'yk-libback' in _s[_A:_B], 'library snap on return missing'
assert 'MSQ=210' in _s[_A:_B], 'queue duration missing'
assert 'yk-qback' in _s[_A:_B], 'queue tab-leave reset missing'
_io.open(_p, 'w', encoding='utf-8', newline='').write(_s)
print('sheets: both sheets bottom-glued, top-only motion, equal px/ms (library 250ms/221px, queue 210ms/185px), both reset on tab leave')

# ---- remove the DIAG box: it sits over the library handle so the sheet cannot be closed ----
import re as _re
_s = open(p, encoding='utf-8').read()
_b = len(_s)
for _id in ('yk-diag-head', 'yk-diag-wel', 'yk-diag-upd'):
    _s = _re.sub(r'<script id="%s">.*?</script>' % _id, '', _s, flags=_re.S)
_s = _re.sub(r'<style id="yk-diag-css">.*?</style>', '', _s, flags=_re.S)
_s = _re.sub(r"__ykStage\([^)]*\)\s*;?", '', _s)
assert 'yk-diag' not in _s, 'diag blocks still present'
open(p, 'w', encoding='utf-8', newline='').write(_s)
print('DIAG box removed', _b, '->', len(_s))

PY

python3 - <<'PYBOOT'
import io
J = 'src/app/src/main/java/com/YouSaKinG/app'
m = 'src/app/src/main/AndroidManifest.xml'
boot = r"""package com.YouSaKinG.app;

import android.content.ContentProvider;
import android.content.ContentValues;
import android.content.Context;
import android.database.Cursor;
import android.net.Uri;

/**
 * Stands in for Firebase's own startup provider. On a device without Google Play Services it
 * returns at once and never loads a Firebase class. Where Play Services is present it initialises
 * FirebaseApp exactly as before, so a push still arrives while the app is closed.
 */
public class YkBoot extends ContentProvider {
    private static boolean hasGms(Context c) {
        if (c == null) return false;
        try {
            c.getPackageManager().getPackageInfo("com.google.android.gms", 0);
            return true;
        } catch (Throwable t) {
            return false;
        }
    }

    @Override
    public boolean onCreate() {
        try {
            Context c = getContext();
            if (c != null && hasGms(c)) {
                com.google.firebase.FirebaseApp.initializeApp(c);
            }
        } catch (Throwable ignored) {
        }
        return true;
    }

    @Override
    public Cursor query(Uri u, String[] p, String s, String[] a, String o) { return null; }

    @Override
    public String getType(Uri u) { return null; }

    @Override
    public Uri insert(Uri u, ContentValues v) { return null; }

    @Override
    public int delete(Uri u, String s, String[] a) { return 0; }

    @Override
    public int update(Uri u, ContentValues v, String s, String[] a) { return 0; }
}
"""
boot = boot.replace('\n' + ' ' * 10, '\n')
io.open(J + '/YkBoot.java', 'w', encoding='utf-8', newline='').write(boot)
s = io.open(m, encoding='utf-8').read()
assert 'FirebaseInitProvider' in s, 'the guard step did not run first'
assert '.YkBoot' not in s, 'YkBoot already in the manifest'
add = ('        <provider android:name=".YkBoot"\n'
       '            android:authorities="${applicationId}.ykboot"\n'
       '            android:exported="false"\n'
       '            android:initOrder="100" />\n')
s = s.replace('    </application>', add + '    </application>', 1)
io.open(m, 'w', encoding='utf-8', newline='').write(s)
assert '.YkBoot' in io.open(m, encoding='utf-8').read(), 'YkBoot missing from the manifest'
print('YkBoot provider written: FirebaseApp starts only where Play Services exists')
PYBOOT
test -f src/app/src/main/java/com/YouSaKinG/app/YkBoot.java || { echo "bootfix did not write YkBoot"; exit 1; }
grep -q '.YkBoot' src/app/src/main/AndroidManifest.xml || { echo "bootfix did not patch the manifest"; exit 1; }
grep -q 'FirebaseInitProvider' src/app/src/main/AndroidManifest.xml || { echo "FirebaseInitProvider is back"; exit 1; }
echo "bootfix verified: FirebaseApp starts only where Google Play Services exists"

)

# ---- Cheap row render and lazy tag fix
(
python3 - <<'PYCAP'
# -*- coding: utf-8 -*-
import io, sys, base64
p='src/app/src/main/assets/www/index.html'
t=io.open(p,encoding='utf-8').read()
if 'window.__ykBulk' in t: sys.exit('caps already present')
OBS_OLD=base64.b64decode("bmV3IE11dGF0aW9uT2JzZXJ2ZXIobXM9Pm1zLmZvckVhY2gobT0+e2lmKG0udHlwZT09PSdjaGFyYWN0ZXJEYXRhJyl2dChtLnRhcmdldCk7ZWxzZSBpZihtLnR5cGU9PT0nYXR0cmlidXRlcycpdmEobS50YXJnZXQpO2Vsc2UgbS5hZGRlZE5vZGVzLmZvckVhY2goeD0+e2lmKHgubm9kZVR5cGU9PT0zfHx4Lm5vZGVUeXBlPT09MSl3YWxrKHgpfSl9KSkub2JzZXJ2ZShkb2N1bWVudC5ib2R5LHtzdWJ0cmVlOnRydWUsY2hpbGRMaXN0OnRydWUsY2hhcmFjdGVyRGF0YTp0cnVlLGF0dHJpYnV0ZXM6dHJ1ZSxhdHRyaWJ1dGVGaWx0ZXI6QVR9KTs=").decode("utf-8")
OBS_NEW=base64.b64decode("bmV3IE11dGF0aW9uT2JzZXJ2ZXIoZnVuY3Rpb24obXMpe2lmKHdpbmRvdy5fX3lrQnVsaylyZXR1cm47dHJ5e2NsZWFyVGltZW91dCh3aW5kb3cuX195a01UKTt3aW5kb3cuX195a01UPXNldFRpbWVvdXQoZnVuY3Rpb24oKXt2YXIgbj0wO21zLmZvckVhY2goZnVuY3Rpb24obSl7aWYobj49MTUwKXJldHVybjtuKys7aWYobS50eXBlPT09J2NoYXJhY3RlckRhdGEnKXZ0KG0udGFyZ2V0KTtlbHNlIGlmKG0udHlwZT09PSdhdHRyaWJ1dGVzJyl2YShtLnRhcmdldCk7ZWxzZSBtLmFkZGVkTm9kZXMuZm9yRWFjaChmdW5jdGlvbih4KXtpZih4Lm5vZGVUeXBlPT09Myl3YWxrKHgpO2Vsc2UgaWYoeC5ub2RlVHlwZT09PTEpe2lmKHgucXVlcnlTZWxlY3RvckFsbCgnKicpLmxlbmd0aD4yNTApcmV0dXJuO3dhbGsoeCl9fSl9KX0sMTUwKX1jYXRjaChfKXt9fSkub2JzZXJ2ZShkb2N1bWVudC5ib2R5LHtzdWJ0cmVlOnRydWUsY2hpbGRMaXN0OnRydWUsY2hhcmFjdGVyRGF0YTp0cnVlLGF0dHJpYnV0ZXM6dHJ1ZSxhdHRyaWJ1dGVGaWx0ZXI6QVR9KTs=").decode("utf-8")
TR_OLD=base64.b64decode("ZnVuY3Rpb24gdHIocyxhdCl7").decode("utf-8")
TR_NEW=base64.b64decode("dmFyIF9feWtUckM9bmV3IE1hcCgpO2Z1bmN0aW9uIHRyKHMsYXQpe3RyeXtpZighYXQmJl9feWtUckMuaGFzKHMpKXJldHVybiBfX3lrVHJDLmdldChzKX1jYXRjaChfKXt9dmFyIF9fcj1fX3lrVHIwKHMsYXQpO3RyeXtpZighYXQpe2lmKF9feWtUckMuc2l6ZT40MDAwKV9feWtUckMuY2xlYXIoKTtfX3lrVHJDLnNldChzLF9fcil9fWNhdGNoKF8pe31yZXR1cm4gX19yfQpmdW5jdGlvbiBfX3lrVHIwKHMsYXQpew==").decode("utf-8")
RL_OLD=base64.b64decode("ZnVuY3Rpb24gcmVuZGVyTGliKCl7").decode("utf-8")
RL_NEW=base64.b64decode("ZnVuY3Rpb24gcmVuZGVyTGliKCl7d2luZG93Ll9feWtCdWxrPTE7dHJ5e3JldHVybiBfX3lrUkwwLmFwcGx5KHRoaXMsYXJndW1lbnRzKX1maW5hbGx5e3dpbmRvdy5fX3lrQnVsaz0wO3RyeXt3YWxrKGRvY3VtZW50LmdldEVsZW1lbnRCeUlkKCdsaXN0JykpfWNhdGNoKF8pe319fQpmdW5jdGlvbiBfX3lrUkwwKCl7").decode("utf-8")
BOOT=base64.b64decode("dmFyIGc9c2V0VGltZW91dChmaW4sMjAwMCk7").decode("utf-8")
FIX_NEW=base64.b64decode("d2luZG93LmZpeFRhZ3M9KGFzeW5jIGZ1bmN0aW9uKCl7dHJ5e3ZhciBiYWQ9L1tcdTMwNDAtXHUzMGZmXHUzNDAwLVx1OWZmZlx1YWMwMC1cdWQ3YWZdfFtcdTAwQzAtXHUwMEZGXXszLH0vO3ZhciB1bD1kb2N1bWVudC5nZXRFbGVtZW50QnlJZCgnbGlzdCcpO2lmKCF1bClyZXR1cm47dmFyIG5hbWVzPXt9O1tdLnNsaWNlLmNhbGwodWwuY2hpbGRyZW4pLnNsaWNlKDAsNjApLmZvckVhY2goZnVuY3Rpb24obGkpe3ZhciBuPWxpLnF1ZXJ5U2VsZWN0b3IoJy5uJyk7aWYobiYmbi50ZXh0Q29udGVudCluYW1lc1tuLnRleHRDb250ZW50LnRyaW0oKV09MX0pO3ZhciBkb25lPTA7Zm9yKHZhciBpPTA7aTxsaWIubGVuZ3RoJiZkb25lPDI1O2krKyl7dmFyIHM9bGliW2ldO2lmKCFzfHxzLnR2PT09Mnx8KCFzLmJsb2ImJiFzLnVyaSkpY29udGludWU7aWYoIShuYW1lc1tzLnRpdGxlXXx8bmFtZXNbcy5uYW1lXSkpY29udGludWU7aWYoIShiYWQudGVzdChzLnRpdGxlKXx8YmFkLnRlc3Qocy5hcnRpc3QpfHxiYWQudGVzdChzLmFsYnVtKSkpY29udGludWU7ZG9uZSsrO3RyeXt2YXIgdD1hd2FpdCB0YWdzKHMuYmxvYnx8bGlua0ZpbGUoe3VyaTpzLnVyaSxzaXplOnMuc2l6ZX0pKTt2YXIgbnQ9dC50aXRsZXx8cy50aXRsZSxuYT10LmFydGlzdHx8cy5hcnRpc3Qsbmw9dC5hbGJ1bXx8cy5hbGJ1bTtpZihudCE9PXMudGl0bGV8fG5hIT09cy5hcnRpc3R8fG5sIT09cy5hbGJ1bSl7cy50aXRsZT1udDtzLmFydGlzdD1uYTtzLmFsYnVtPW5sfXMudHY9Mjthd2FpdCBkYm9wKCdwdXQnLHMsMSl9Y2F0Y2goXyl7fX19Y2F0Y2goXyl7fX0pOwo=").decode("utf-8")
for nm,a in [('obs',OBS_OLD),('tr',TR_OLD),('rl',RL_OLD),('boot',BOOT)]:
    if t.count(a)!=1: sys.exit('anchor %s %d' % (nm,t.count(a)))
t=t.replace(OBS_OLD,OBS_NEW,1)
t=t.replace(TR_OLD,TR_NEW,1)
t=t.replace(RL_OLD,RL_NEW,1)
t=t.replace(BOOT,FIX_NEW+BOOT,1)
io.open(p,'w',encoding='utf-8',newline='').write(t)
print('caps applied', len(t))
PYCAP
grep -q 'window.__ykBulk' src/app/src/main/assets/www/index.html || { echo "bulk flag missing"; exit 1; }
grep -q '__ykTrC' src/app/src/main/assets/www/index.html || { echo "tr cache missing"; exit 1; }
grep -q 'window.fixTags=(async function()' src/app/src/main/assets/www/index.html || { echo "lazy fixTags missing"; exit 1; }
echo "caps verified"

)

# ---- Sheet fixes (row gap, page lock, header strip)
(
B64='IyAtKi0gY29kaW5nOiB1dGYtOCAtKi0KIiIiVGhyZWUgZml4ZXMgZm9yIHRoZSBsaWJyYXJ5IHNoZWV0LCBhcHBsaWVkIHRvIGFzc2V0cy93d3cvaW5kZXguaHRtbC4KSWRlbXBvdGVudDogcnVubmluZyB0d2ljZSBjaGFuZ2VzIG5vdGhpbmcuCjEpIG9wZW4gc2hlZXQgc3RvcHMgYXQgdGhlIHRvcCBjYXJkJ3MgdG9wIGVkZ2UgKG9wZW5UID0gY3IudG9wKSBzbyB0aGUgZ2FwIHVuZGVyIHRoZSBhcHAgYmFyIGlzIHRoZSBzYW1lIG9wZW4gYW5kIGNsb3NlZC4KMikgcGFnZSBzY3JvbGwgaXMgbG9ja2VkIHdoaWxlIHRoZSBsaWJyYXJ5IHRhYiBpcyBzaG93aW5nLCBzbyB0aGUgdG9wIGNhcmQgY2Fubm90IG1vdmUgd2l0aCB0aGUgZHJhZy4KMykgYSByZWFsIG9wYXF1ZSBzdHJpcCBhYm92ZSB0aGUgc3RpY2t5IHNoZWV0IGhlYWRlciwgc28gc2Nyb2xsZWQgcm93cyBjYW4gbmV2ZXIgc2hvdyBhYm92ZSBpdC4KIiIiCmltcG9ydCBpbywgc3lzCgpQID0gc3lzLmFyZ3ZbMV0gaWYgbGVuKHN5cy5hcmd2KSA+IDEgZWxzZSAnYXNzZXRzL3d3dy9pbmRleC5odG1sJwpzID0gaW8ub3BlbihQLCBlbmNvZGluZz0ndXRmLTgnKS5yZWFkKCkKb3JpZyA9IHMKbG9nID0gW10KCiMgMSkgZ2FwOiBvcGVuVCA9IGNyLnRvcApvbGQxID0gInZhciBjbG9zZWRUPU1hdGgucm91bmQoY3IuYm90dG9tKSs4LG9wZW5UPU1hdGgucm91bmQobHIudG9wKTsiCm5ldzEgPSAidmFyIGNsb3NlZFQ9TWF0aC5yb3VuZChjci5ib3R0b20pKzgsb3BlblQ9TWF0aC5yb3VuZChjci50b3ApOyIKaWYgb2xkMSBpbiBzOgogICAgcyA9IHMucmVwbGFjZShvbGQxLCBuZXcxKTsgbG9nLmFwcGVuZCgnMSBnYXA6IG9wZW5UIC0+IGNyLnRvcCcpCmVsaWYgbmV3MSBpbiBzOgogICAgbG9nLmFwcGVuZCgnMSBnYXA6IGFscmVhZHknKQplbHNlOgogICAgcmFpc2UgU3lzdGVtRXhpdCgnRkFJTCAxOiBsZigpIGxpbmUgbm90IGZvdW5kJykKCiMgMikgbG9jayB0aGUgcGFnZSBzY3JvbGwgd2hpbGUgdGhlIGxpYnJhcnkgdGFiIGlzIHZpc2libGUKYW5jaG9yID0gIiBmdW5jdGlvbiBsZigpe1xuIgppZiAiZnVuY3Rpb24geWtQYWdlTG9jaygiIG5vdCBpbiBzOgogICAgbG9ja2ZuID0gKCIgZnVuY3Rpb24geWtQYWdlTG9jaygpe3ZhciBsPXBhbmUoKTt2YXIgb249ISFsJiYhbC5oaWRkZW47IgogICAgICAgICAgICAgICJ0cnl7dmFyIG09ZG9jdW1lbnQucXVlcnlTZWxlY3RvcignbWFpbicpOyIKICAgICAgICAgICAgICAiaWYobSl7aWYobS5kYXRhc2V0LnlrcGI9PT11bmRlZmluZWQpbS5kYXRhc2V0LnlrcGI9bS5zdHlsZS5wYWRkaW5nQm90dG9tfHwnQCc7IgogICAgICAgICAgICAgICJ2YXIgd2FudD1vbj8nOHB4JzoobS5kYXRhc2V0LnlrcGI9PT0nQCc/Jyc6bS5kYXRhc2V0LnlrcGIpOyIKICAgICAgICAgICAgICAiaWYobS5zdHlsZS5wYWRkaW5nQm90dG9tIT09d2FudCltLnN0eWxlLnBhZGRpbmdCb3R0b209d2FudH0iCiAgICAgICAgICAgICAgInZhciBzZT1kb2N1bWVudC5zY3JvbGxpbmdFbGVtZW50OyIKICAgICAgICAgICAgICAidmFyIGZpdHM9IXNlfHxzZS5zY3JvbGxIZWlnaHQ8PXNlLmNsaWVudEhlaWdodCsxOyIKICAgICAgICAgICAgICAidmFyIHcyPShvbiYmZml0cyk/J2hpZGRlbic6Jyc7IgogICAgICAgICAgICAgICJpZihkb2N1bWVudC5kb2N1bWVudEVsZW1lbnQuc3R5bGUub3ZlcmZsb3chPT13Milkb2N1bWVudC5kb2N1bWVudEVsZW1lbnQuc3R5bGUub3ZlcmZsb3c9dzJ9Y2F0Y2goXyl7fX1cbiIpCiAgICBpZiBhbmNob3Igbm90IGluIHM6CiAgICAgICAgcmFpc2UgU3lzdGVtRXhpdCgnRkFJTCAyOiBsZigpIGFuY2hvciBub3QgZm91bmQnKQogICAgcyA9IHMucmVwbGFjZShhbmNob3IsIGxvY2tmbiArIGFuY2hvciwgMSkKICAgICMgY2FsbCBpdCBmaXJzdCB0aGluZyBpbiBsZigpLCBiZWZvcmUgdGhlIGhpZGRlbiBlYXJseS1yZXR1cm4KICAgIG9sZDIgPSAiICB2YXIgbD1wYW5lKCkscj1zaGVldCgpLGM9dG9wQ2FyZCgpLG5hdj1kb2N1bWVudC5xdWVyeVNlbGVjdG9yKCduYXYnKTtcbiAgaWYobCYmbC5oaWRkZW4pIgogICAgbmV3MiA9ICIgIHlrUGFnZUxvY2soKTtcbiAgdmFyIGw9cGFuZSgpLHI9c2hlZXQoKSxjPXRvcENhcmQoKSxuYXY9ZG9jdW1lbnQucXVlcnlTZWxlY3RvcignbmF2Jyk7XG4gIGlmKGwmJmwuaGlkZGVuKSIKICAgIGlmIG9sZDIgbm90IGluIHM6CiAgICAgICAgcmFpc2UgU3lzdGVtRXhpdCgnRkFJTCAyYjogbGYoKSBib2R5IGFuY2hvciBub3QgZm91bmQnKQogICAgcyA9IHMucmVwbGFjZShvbGQyLCBuZXcyLCAxKQogICAgbG9nLmFwcGVuZCgnMiBwYWdlIGxvY2s6IGFkZGVkIHlrUGFnZUxvY2soKSBhbmQgY2FsbCBmcm9tIGxmKCknKQplbHNlOgogICAgbG9nLmFwcGVuZCgnMiBwYWdlIGxvY2s6IGFscmVhZHknKQoKIyAzKSBvcGFxdWUgc3RyaXAgYWJvdmUgdGhlIHN0aWNreSBoZWFkZXIgKHJlYWwgYm94LCBub3QganVzdCB0aGUgYm94LXNoYWRvdykKY3NzMyA9ICgiPHN0eWxlIGlkPVwieWstbGhzdHJpcFwiPiIKICAgICAgICAiaHRtbCBib2R5ICN0LWxpYiAjeWstbGhhbmRsZXtpc29sYXRpb246aXNvbGF0ZSFpbXBvcnRhbnR9IgogICAgICAgICJodG1sIGJvZHkgI3QtbGliICN5ay1saGFuZGxlOjpiZWZvcmV7Y29udGVudDpcIlwiO3Bvc2l0aW9uOmFic29sdXRlO2xlZnQ6MDtyaWdodDowO2JvdHRvbToxMDAlOyIKICAgICAgICAiaGVpZ2h0OjQwcHg7YmFja2dyb3VuZC1jb2xvcjp2YXIoLS1jYXJkLCMyMDFiM2YpIWltcG9ydGFudDtwb2ludGVyLWV2ZW50czpub25lO3otaW5kZXg6MH0iCiAgICAgICAgIjwvc3R5bGU+IikKaWYgJ2lkPSJ5ay1saHN0cmlwIicgbm90IGluIHM6CiAgICBpZiAnPC9oZWFkPicgbm90IGluIHM6CiAgICAgICAgcmFpc2UgU3lzdGVtRXhpdCgnRkFJTCAzOiBubyA8L2hlYWQ+JykKICAgIHMgPSBzLnJlcGxhY2UoJzwvaGVhZD4nLCBjc3MzICsgJzwvaGVhZD4nLCAxKQogICAgbG9nLmFwcGVuZCgnMyBoZWFkZXIgc3RyaXA6IGNzcyBhZGRlZCcpCmVsc2U6CiAgICBsb2cuYXBwZW5kKCczIGhlYWRlciBzdHJpcDogYWxyZWFkeScpCgppZiBzICE9IG9yaWc6CiAgICBpby5vcGVuKFAsICd3JywgZW5jb2Rpbmc9J3V0Zi04JywgbmV3bGluZT0nJykud3JpdGUocykKcHJpbnQoJ1BBVENIRUQnIGlmIHMgIT0gb3JpZyBlbHNlICdVTkNIQU5HRUQnKQpmb3IgbCBpbiBsb2c6IHByaW50KCcgLScsIGwpCg=='
printf '%s' "$B64" | base64 -d > /tmp/sheetfix.py
test -s /tmp/sheetfix.py || { echo "sheetfix.py did not decode"; exit 1; }
python3 /tmp/sheetfix.py src/app/src/main/assets/www/index.html
W3=src/app/src/main/assets/www/index.html
grep -q 'openT=Math.round(cr.top)' $W3 || { echo "sheetfix: row gap not applied"; exit 1; }
grep -q 'function ykPageLock(' $W3 || { echo "sheetfix: page lock not applied"; exit 1; }
grep -q 'ykPageLock();' $W3 || { echo "sheetfix: page lock not called"; exit 1; }
grep -q 'id="yk-lhstrip"' $W3 || { echo "sheetfix: header strip not applied"; exit 1; }
echo "sheetfix verified: row gap, page lock, header strip"

)

# ---- Sheet structure (opaque full-width bar, list clipped below it)
(
printf '%s' 'IyAtKi0gY29kaW5nOiB1dGYtOCAtKi0KIiIiU3RydWN0dXJhbCBmaXggZm9yIHRoZSBsaWJyYXJ5IHNoZWV0IChiNTQ4KTogdGhlIGhlYWRlciBsaXZlcyBvdXRzaWRlIHRoZSBzY3JvbGwKY29udGFpbmVyLCBzbyBubyByb3cgY2FuIGV2ZXIgYmUgcGFpbnRlZCBpbiB0aGUgaGVhZGVyIGJhbmQuIFRoZSBzaGVldCBpcyBhIGZsZXgKY29sdW1uOiBvcGFxdWUgaGVhZGVyIChmaXhlZCBoZWlnaHQpICsgYSBzY3JvbGxlciBiZWxvdyBpdC4gVGhlIHBhZ2UgaXRzZWxmIGNhbm5vdApzY3JvbGwgd2hpbGUgdGhlIGxpYnJhcnkgdGFiIGlzIHZpc2libGUgKGJvZHkgaXMgZml4ZWQpLCBzbyB0aGUgdG9wIGNhcmQgY2Fubm90IG1vdmUuCklkZW1wb3RlbnQuIiIiCmltcG9ydCBpbywgc3lzCgpQID0gc3lzLmFyZ3ZbMV0gaWYgbGVuKHN5cy5hcmd2KSA+IDEgZWxzZSAnYXNzZXRzL3d3dy9pbmRleC5odG1sJwpzID0gaW8ub3BlbihQLCBlbmNvZGluZz0ndXRmLTgnKS5yZWFkKCkKb3JpZyA9IHMKbG9nID0gW10KCkNTUyA9ICgnPHN0eWxlIGlkPSJ5ay1zaGVldDItY3NzIj4nCiAnaHRtbCBib2R5ICN0LWxpYiAjeWstcmVzY2FyZCN5ay1yZXNjYXJke2Rpc3BsYXk6ZmxleCFpbXBvcnRhbnQ7ZmxleC1kaXJlY3Rpb246Y29sdW1uIWltcG9ydGFudDsnCiAnb3ZlcmZsb3c6aGlkZGVuIWltcG9ydGFudDtvdmVyZmxvdy15OmhpZGRlbiFpbXBvcnRhbnQ7cGFkZGluZzowIWltcG9ydGFudDtvdmVyc2Nyb2xsLWJlaGF2aW9yOmNvbnRhaW4haW1wb3J0YW50fScKICdodG1sIGJvZHkgI3QtbGliICN5ay1yZXNjYXJkI3lrLXJlc2NhcmQ+I3lrLWxoYW5kbGV7cG9zaXRpb246cmVsYXRpdmUhaW1wb3J0YW50O3RvcDphdXRvIWltcG9ydGFudDsnCiAnbGVmdDphdXRvIWltcG9ydGFudDtyaWdodDphdXRvIWltcG9ydGFudDt3aWR0aDoxMDAlIWltcG9ydGFudDttYXJnaW46MCFpbXBvcnRhbnQ7b3JkZXI6MCFpbXBvcnRhbnQ7JwogJ3otaW5kZXg6MyFpbXBvcnRhbnQ7ZmxleDowIDAgMjhweCFpbXBvcnRhbnQ7YmFja2dyb3VuZC1jb2xvcjp2YXIoLS1jYXJkLCMyMDFiM2YpIWltcG9ydGFudDsnCiAnYm94LXNoYWRvdzpub25lIWltcG9ydGFudDtpc29sYXRpb246YXV0byFpbXBvcnRhbnQ7dHJhbnNmb3JtOm5vbmUhaW1wb3J0YW50fScKICdodG1sIGJvZHkgI3QtbGliICN5ay1yZXNjYXJkI3lrLXJlc2NhcmQ+I3lrLWxoYW5kbGU6OmJlZm9yZXtjb250ZW50Om5vbmUhaW1wb3J0YW50O2Rpc3BsYXk6bm9uZSFpbXBvcnRhbnQ7aGVpZ2h0OjAhaW1wb3J0YW50fScKICdodG1sIGJvZHkgI3QtbGliICN5ay1yZXNjYXJkI3lrLXJlc2NhcmQ+I3lrLWxzY3JvbGx7b3JkZXI6MSFpbXBvcnRhbnQ7ZmxleDoxIDEgYXV0byFpbXBvcnRhbnQ7bWluLWhlaWdodDowIWltcG9ydGFudDsnCiAnb3ZlcmZsb3cteTphdXRvIWltcG9ydGFudDtvdmVyZmxvdy14OmhpZGRlbiFpbXBvcnRhbnQ7b3ZlcnNjcm9sbC1iZWhhdmlvcjpjb250YWluIWltcG9ydGFudDsnCiAnLXdlYmtpdC1vdmVyZmxvdy1zY3JvbGxpbmc6dG91Y2ghaW1wb3J0YW50O2JhY2tncm91bmQtY29sb3I6dmFyKC0tY2FyZCwjMjAxYjNmKSFpbXBvcnRhbnQ7JwogJ3BhZGRpbmc6MCAxNnB4IWltcG9ydGFudDtib3gtc2l6aW5nOmJvcmRlci1ib3ghaW1wb3J0YW50O3Bvc2l0aW9uOnJlbGF0aXZlIWltcG9ydGFudDt6LWluZGV4OjEhaW1wb3J0YW50fScKICdodG1sLnlrLWxpYm9wZW4saHRtbC55ay1saWJvcGVuIGJvZHl7b3ZlcmZsb3c6aGlkZGVuIWltcG9ydGFudDtoZWlnaHQ6MTAwJSFpbXBvcnRhbnR9JwogJ2h0bWwueWstbGlib3BlbiBib2R5e3Bvc2l0aW9uOmZpeGVkIWltcG9ydGFudDtsZWZ0OjAhaW1wb3J0YW50O3JpZ2h0OjAhaW1wb3J0YW50O3RvcDowIWltcG9ydGFudDsnCiAnYm90dG9tOjAhaW1wb3J0YW50O3dpZHRoOjEwMCUhaW1wb3J0YW50fScKICc8L3N0eWxlPicpCgppZiAnaWQ9InlrLXNoZWV0Mi1jc3MiJyBub3QgaW4gczoKICAgIGlmICc8L2hlYWQ+JyBub3QgaW4gczogcmFpc2UgU3lzdGVtRXhpdCgnRkFJTDogbm8gPC9oZWFkPicpCiAgICBzID0gcy5yZXBsYWNlKCc8L2hlYWQ+JywgQ1NTICsgJzwvaGVhZD4nLCAxKTsgbG9nLmFwcGVuZCgnY3NzIGFkZGVkJykKZWxzZToKICAgIGxvZy5hcHBlbmQoJ2NzczogYWxyZWFkeScpCgpTQiA9ICgnIGZ1bmN0aW9uIHlrU0Iocil7dHJ5e2lmKCFyKXJldHVybiBudWxsO3ZhciBiPWRvY3VtZW50LmdldEVsZW1lbnRCeUlkKCJ5ay1sc2Nyb2xsIik7JwogICAgICAnaWYoIWIpe2I9ZG9jdW1lbnQuY3JlYXRlRWxlbWVudCgiZGl2Iik7Yi5pZD0ieWstbHNjcm9sbCI7ci5hcHBlbmRDaGlsZChiKX0nCiAgICAgICdpZihiLnBhcmVudE5vZGUhPT1yKXIuYXBwZW5kQ2hpbGQoYik7JwogICAgICAndmFyIGg9ZG9jdW1lbnQuZ2V0RWxlbWVudEJ5SWQoInlrLWxoYW5kbGUiKTsnCiAgICAgICdpZihoJiZoLnBhcmVudE5vZGU9PT1yJiZiLnByZXZpb3VzRWxlbWVudFNpYmxpbmchPT1oKXIuaW5zZXJ0QmVmb3JlKGIsaC5uZXh0U2libGluZyk7JwogICAgICAncmV0dXJuIGJ9Y2F0Y2goXyl7cmV0dXJuIHJ9fVxuJykKaWYgJ2Z1bmN0aW9uIHlrU0IoJyBub3QgaW4gczoKICAgIGEgPSAicmVzdWx0cyBnZXQgYSBzZXBhcmF0ZSBjYXJkIGJlbG93IGl0ICovXG4oZnVuY3Rpb24oKXtcbiBmdW5jdGlvbiBlbnN1cmUoKXsiCiAgICBpZiBzLmNvdW50KGEpICE9IDE6IHJhaXNlIFN5c3RlbUV4aXQoJ0ZBSUw6IGVuc3VyZSBhbmNob3IgJWQnICUgcy5jb3VudChhKSkKICAgIHMgPSBzLnJlcGxhY2UoYSwgInJlc3VsdHMgZ2V0IGEgc2VwYXJhdGUgY2FyZCBiZWxvdyBpdCAqL1xuKGZ1bmN0aW9uKCl7XG4iICsgU0IgKyAiIGZ1bmN0aW9uIGVuc3VyZSgpeyIsIDEpCiAgICBsb2cuYXBwZW5kKCd5a1NCIGhlbHBlciBhZGRlZCcpCmVsc2U6CiAgICBsb2cuYXBwZW5kKCd5a1NCOiBhbHJlYWR5JykKCnJlcHMgPSBbCiAoJ2lmKHBoJiZwaC5wYXJlbnROb2RlIT09cilyLmFwcGVuZENoaWxkKHBoKTsnLAogICd2YXIgYj15a1NCKHIpO2lmKHBoJiZwaC5wYXJlbnROb2RlIT09YiliLmFwcGVuZENoaWxkKHBoKTsnKSwKICgnaWYobGlzdC5wYXJlbnROb2RlIT09cilyLmFwcGVuZENoaWxkKGxpc3QpOycsCiAgJ2lmKGxpc3QucGFyZW50Tm9kZSE9PWIpYi5hcHBlbmRDaGlsZChsaXN0KTsnKSwKICgnaWYoY250LnBhcmVudE5vZGUhPT1yKXIuYXBwZW5kQ2hpbGQoY250KTsnLAogICdpZihjbnQucGFyZW50Tm9kZSE9PWIpYi5hcHBlbmRDaGlsZChjbnQpOycpLApdCmlmICd5a1NCKHIpO2lmKHBoJyBub3QgaW4gczoKICAgIGZvciBvbGQsIG5ldyBpbiByZXBzOgogICAgICAgIGlmIHMuY291bnQob2xkKSAhPSAxOiByYWlzZSBTeXN0ZW1FeGl0KCdGQUlMOiBhbmNob3IgJXIgY291bnQgJWQnICUgKG9sZCwgcy5jb3VudChvbGQpKSkKICAgICAgICBzID0gcy5yZXBsYWNlKG9sZCwgbmV3LCAxKQogICAgbG9nLmFwcGVuZCgnZW5zdXJlKCkgbm93IGZpbGxzIHRoZSBzY3JvbGwgYm94JykKZWxzZToKICAgIGxvZy5hcHBlbmQoJ2Vuc3VyZSgpOiBhbHJlYWR5JykKCkxPQ0tfT0xEID0gJ3ZhciBsPXBhbmUoKTt2YXIgb249ISFsJiYhbC5oaWRkZW47JwpMT0NLX05FVyA9ICgndmFyIGw9cGFuZSgpO3ZhciBvbj0hIWwmJiFsLmhpZGRlbjsnCiAgICAgICAgICAgICd0cnl7ZG9jdW1lbnQuZG9jdW1lbnRFbGVtZW50LmNsYXNzTGlzdC50b2dnbGUoInlrLWxpYm9wZW4iLG9uKTtpZihvbil3aW5kb3cuc2Nyb2xsVG8oMCwwKX1jYXRjaChfKXt9JykKaWYgJ3lrLWxpYm9wZW4nIG5vdCBpbiBzLnNwbGl0KCdpZD0ieWstc2hlZXQyLWNzcyInKVsxXSBpZiAnaWQ9InlrLXNoZWV0Mi1jc3MiJyBpbiBzIGVsc2UgVHJ1ZToKICAgIHBhc3MKaWYgJ2NsYXNzTGlzdC50b2dnbGUoInlrLWxpYm9wZW4iJyBub3QgaW4gczoKICAgIGlmIHMuY291bnQoTE9DS19PTEQpICE9IDE6IHJhaXNlIFN5c3RlbUV4aXQoJ0ZBSUw6IHlrUGFnZUxvY2sgYW5jaG9yICVkJyAlIHMuY291bnQoTE9DS19PTEQpKQogICAgcyA9IHMucmVwbGFjZShMT0NLX09MRCwgTE9DS19ORVcsIDEpOyBsb2cuYXBwZW5kKCdwYWdlIGxvY2sgbm93IGZyZWV6ZXMgdGhlIGJvZHknKQplbHNlOgogICAgbG9nLmFwcGVuZCgncGFnZSBsb2NrOiBhbHJlYWR5JykKCmlmIHMgIT0gb3JpZzoKICAgIGlvLm9wZW4oUCwgJ3cnLCBlbmNvZGluZz0ndXRmLTgnLCBuZXdsaW5lPScnKS53cml0ZShzKQpwcmludCgnUEFUQ0hFRCcgaWYgcyAhPSBvcmlnIGVsc2UgJ1VOQ0hBTkdFRCcpCmZvciBsIGluIGxvZzogcHJpbnQoJyAtJywgbCkK' | base64 -d > /tmp/sheet2.py
test -s /tmp/sheet2.py || { echo "sheet2.py did not decode"; exit 1; }
python3 /tmp/sheet2.py src/app/src/main/assets/www/index.html
W3=src/app/src/main/assets/www/index.html
grep -q 'id="yk-sheet2-css"' $W3 || { echo "sheet2: css missing"; exit 1; }
grep -q 'function ykSB(' $W3 || { echo "sheet2: scroll box helper missing"; exit 1; }
grep -q 'ykSB(r);if(ph' $W3 || { echo "sheet2: list not moved into the scroll box"; exit 1; }
grep -q 'classList.toggle("yk-libopen"' $W3 || { echo "sheet2: page freeze missing"; exit 1; }
echo "sheet2 verified: header outside the scroll box, page frozen while the library is open"

)

# ---- Sheet diagnostics in the faults report
(
printf '%s' 'IyAtKi0gY29kaW5nOiB1dGYtOCAtKi0KIiIiRGlhZ25vc3RpYyBsb2dnaW5nIGZvciB0aGUgbGlicmFyeSBzaGVldCArIHRvcCBjYXJkLCBzaG93biBpbiB0aGUgZmF1bHRzIHJlcG9ydC4KSWRlbXBvdGVudC4gQWRkczogYSBzY3JvbGwgc2FtcGxlciAobGFzdCA4IHNhbXBsZXMpLCBhIHlrUGFnZUxvY2sgY2FsbCBjb3VudGVyLAphbmQgYSBuZXcgwqvYtNmK2Kog2KfZhNmF2YPYqtio2KnCuyBzZWN0aW9uIGluIHRoZSBmYXVsdHMgc2NyZWVuLiBObyBiZWhhdmlvdXIgY2hhbmdlLiIiIgppbXBvcnQgaW8sIHN5cwoKUCA9IHN5cy5hcmd2WzFdIGlmIGxlbihzeXMuYXJndikgPiAxIGVsc2UgJ2Fzc2V0cy93d3cvaW5kZXguaHRtbCcKcyA9IGlvLm9wZW4oUCwgZW5jb2Rpbmc9J3V0Zi04JykucmVhZCgpCm9yaWcgPSBzCmxvZyA9IFtdCgpKUyA9IHInJyc8c2NyaXB0IGlkPSJ5ay1kaWFnLWpzIj4oZnVuY3Rpb24oKXsKaWYod2luZG93Ll9feWtEaWFnUmVhZHkpcmV0dXJuOyB3aW5kb3cuX195a0RpYWdSZWFkeT0xOwp2YXIgUz1bXSxNQVg9ODsKZnVuY3Rpb24gY3MoZSxwKXt0cnl7cmV0dXJuIGdldENvbXB1dGVkU3R5bGUoZSlbcF19Y2F0Y2goXyl7cmV0dXJuICcnfX0KZnVuY3Rpb24gdGFnKGUpe2lmKCFlKXJldHVybiAnbnVsbCc7dmFyIHM9ZS50YWdOYW1lO2lmKGUuaWQpcys9JyMnK2UuaWQ7dmFyIGM9KHR5cGVvZiBlLmNsYXNzTmFtZT09PSdzdHJpbmcnKT9lLmNsYXNzTmFtZS50cmltKCkuc3BsaXQoL1xzKy8pWzBdOicnO2lmKGMpcys9Jy4nK2M7cmV0dXJuIHN9CmZ1bmN0aW9uIHByb2JlKHgseSl7dHJ5e3JldHVybiB0YWcoZG9jdW1lbnQuZWxlbWVudEZyb21Qb2ludCh4LHkpKX1jYXRjaChfKXtyZXR1cm4gJz8nfX0KZnVuY3Rpb24gcmMoZSl7aWYoIWUpcmV0dXJuIG51bGw7dmFyIGI9ZS5nZXRCb3VuZGluZ0NsaWVudFJlY3QoKTtyZXR1cm4gW01hdGgucm91bmQoYi50b3ApLE1hdGgucm91bmQoYi5ib3R0b20pXX0KZnVuY3Rpb24gc2FtcGxlKHdoeSl7CiAgdHJ5ewogICAgdmFyIGg9ZG9jdW1lbnQuZ2V0RWxlbWVudEJ5SWQoJ3lrLWxoYW5kbGUnKSxyPWRvY3VtZW50LmdldEVsZW1lbnRCeUlkKCd5ay1yZXNjYXJkJyksbD1kb2N1bWVudC5nZXRFbGVtZW50QnlJZCgnbGlzdCcpOwogICAgdmFyIHNlPWRvY3VtZW50LnNjcm9sbGluZ0VsZW1lbnR8fGRvY3VtZW50LmRvY3VtZW50RWxlbWVudDsKICAgIHZhciBoYj1oP2guZ2V0Qm91bmRpbmdDbGllbnRSZWN0KCk6bnVsbCwgZmlyc3Q9bnVsbDsKICAgIGlmKGhiJiZsKXt2YXIgcm93cz1bXS5zbGljZS5jYWxsKGwuY2hpbGRyZW4pOwogICAgICBmb3IodmFyIGk9MDtpPHJvd3MubGVuZ3RoO2krKyl7dmFyIGI9cm93c1tpXS5nZXRCb3VuZGluZ0NsaWVudFJlY3QoKTtpZihiLmJvdHRvbT5oYi50b3AtMil7Zmlyc3Q9cm93c1tpXTticmVha319fQogICAgdmFyIG89e3c6d2h5LHQ6TWF0aC5yb3VuZChwZXJmb3JtYW5jZS5ub3coKSksCiAgICAgIHN5Ok1hdGgucm91bmQod2luZG93LnNjcm9sbFl8fDApLHNoOnNlP3NlLnNjcm9sbEhlaWdodDowLGNoOnNlP3NlLmNsaWVudEhlaWdodDowLHN0Ok1hdGgucm91bmQoc2U/c2Uuc2Nyb2xsVG9wOjApLAogICAgICBobzooZG9jdW1lbnQuZG9jdW1lbnRFbGVtZW50LnN0eWxlLm92ZXJmbG93fHwnLScpKycvJytjcyhkb2N1bWVudC5kb2N1bWVudEVsZW1lbnQsJ292ZXJmbG93JyksCiAgICAgIGJvOihkb2N1bWVudC5ib2R5LnN0eWxlLm92ZXJmbG93fHwnLScpKycvJytjcyhkb2N1bWVudC5ib2R5LCdvdmVyZmxvdycpLAogICAgICBtcDooZnVuY3Rpb24oKXt2YXIgbT1kb2N1bWVudC5xdWVyeVNlbGVjdG9yKCdtYWluJyk7cmV0dXJuIG0/KG0uc3R5bGUucGFkZGluZ0JvdHRvbXx8Jy0nKTonLSd9KSgpLAogICAgICBsazp3aW5kb3cuX195a0RpYWdMS3x8MCwKICAgICAgaGI6cmMoaCksaHA6Y3MoaCwncG9zaXRpb24nKSxoejpjcyhoLCd6SW5kZXgnKSxoZzpjcyhoLCdiYWNrZ3JvdW5kQ29sb3InKSwKICAgICAgaG8yOmNzKGgsJ292ZXJmbG93JyksaGk6Y3MoaCwnaXNvbGF0aW9uJyksaHQ6Y3MoaCwndHJhbnNmb3JtJyksaHc6Y3MoaCwnd2lsbENoYW5nZScpLAogICAgICByYjpyYyhyKSxyczpyP01hdGgucm91bmQoci5zY3JvbGxUb3ApOm51bGwscm86Y3Mociwnb3ZlcmZsb3dZJykscnc6Y3Mociwnd2Via2l0T3ZlcmZsb3dTY3JvbGxpbmcnKSwKICAgICAgcnA6Y3MociwncGFkZGluZ1RvcCcpLHJ0OmNzKHIsJ3RyYW5zZm9ybScpLHJnOmNzKHIsJ2JhY2tncm91bmRDb2xvcicpLAogICAgICBmYjpyYyhmaXJzdCksZnA6Y3MoZmlyc3QsJ3Bvc2l0aW9uJyksZno6Y3MoZmlyc3QsJ3pJbmRleCcpLGZ0OmNzKGZpcnN0LCd0cmFuc2Zvcm0nKSwKICAgICAgZmc6Y3MoZmlyc3QsJ2JhY2tncm91bmRDb2xvcicpLGZvOmNzKGZpcnN0LCdvcGFjaXR5JyksCiAgICAgIHAxOmhiP3Byb2JlKE1hdGgucm91bmQoKGhiLmxlZnQraGIucmlnaHQpLzIpLE1hdGgucm91bmQoaGIudG9wKzQpKTonJywKICAgICAgcDI6aGI/cHJvYmUoTWF0aC5yb3VuZChoYi5sZWZ0KzE4KSxNYXRoLnJvdW5kKGhiLnRvcCs4KSk6JycsCiAgICAgIHAzOmhiP3Byb2JlKE1hdGgucm91bmQoKGhiLmxlZnQraGIucmlnaHQpLzIpLE1hdGgucm91bmQoaGIuYm90dG9tKzYpKTonJ307CiAgICBTLnB1c2gobyk7IGlmKFMubGVuZ3RoPk1BWClTLnNoaWZ0KCk7CiAgfWNhdGNoKF8pe30KfQp3aW5kb3cuX195a0RpYWdTYW1wbGU9c2FtcGxlOwp3aW5kb3cuX195a0RpYWc9ZnVuY3Rpb24oKXtyZXR1cm4ge246Uy5sZW5ndGgsc2FtcGxlczpTLnNsaWNlKCl9fTsKZG9jdW1lbnQuYWRkRXZlbnRMaXN0ZW5lcignc2Nyb2xsJyxmdW5jdGlvbigpe3NhbXBsZSgnc2Nyb2xsJyl9LHRydWUpOwpzZXRJbnRlcnZhbChmdW5jdGlvbigpe3ZhciBsPWRvY3VtZW50LmdldEVsZW1lbnRCeUlkKCd0LWxpYicpO2lmKGwmJiFsLmhpZGRlbilzYW1wbGUoJ3RpY2snKX0sNDAwKTsKc2V0VGltZW91dChmdW5jdGlvbigpe3NhbXBsZSgnYm9vdCcpfSwxMjAwKTsKfSkoKTs8L3NjcmlwdD4nJycKCmlmICdpZD0ieWstZGlhZy1qcyInIG5vdCBpbiBzOgogICAgaWYgJzwvYm9keT4nIG5vdCBpbiBzOiByYWlzZSBTeXN0ZW1FeGl0KCdGQUlMOiBubyA8L2JvZHk+JykKICAgIHMgPSBzLnJlcGxhY2UoJzwvYm9keT4nLCBKUyArICc8L2JvZHk+JywgMSk7IGxvZy5hcHBlbmQoJ2RpYWcgc2NyaXB0IGFkZGVkJykKZWxzZToKICAgIGxvZy5hcHBlbmQoJ2RpYWcgc2NyaXB0OiBhbHJlYWR5JykKCiMgY291bnQgeWtQYWdlTG9jayBjYWxscwppZiAnd2luZG93Ll9feWtEaWFnTEsnIG5vdCBpbiBzOgogICAgYSA9ICdmdW5jdGlvbiB5a1BhZ2VMb2NrKCl7JwogICAgaWYgYSBub3QgaW4gczogcmFpc2UgU3lzdGVtRXhpdCgnRkFJTDogeWtQYWdlTG9jayBub3QgZm91bmQnKQogICAgcyA9IHMucmVwbGFjZShhLCAnZnVuY3Rpb24geWtQYWdlTG9jaygpe3RyeXt3aW5kb3cuX195a0RpYWdMSz0od2luZG93Ll9feWtEaWFnTEt8fDApKzF9Y2F0Y2goXyl7fScsIDEpCiAgICBsb2cuYXBwZW5kKCd5a1BhZ2VMb2NrIGNvdW50ZXIgYWRkZWQnKQplbHNlOgogICAgbG9nLmFwcGVuZCgneWtQYWdlTG9jayBjb3VudGVyOiBhbHJlYWR5JykKCiMgZmF1bHRzIHNjcmVlbiBzZWN0aW9uClNFQyA9ICgiIiIgIHRyeXt2YXIgZGc9KHdpbmRvdy5fX3lrRGlhZyYmd2luZG93Ll9feWtEaWFnKCkpfHx7c2FtcGxlczpbXX07CiAgIGJvZHkuYXBwZW5kQ2hpbGQoc2VjKCfYtNmK2Kog2KfZhNmF2YPYqtio2KknKSk7CiAgIHZhciBzPWRnLnNhbXBsZXNbZGcuc2FtcGxlcy5sZW5ndGgtMV07CiAgIGlmKCFzKXtib2R5LmFwcGVuZENoaWxkKHJvdygn2KfZhNit2KfZhNipJywn2YXZgdmK2LQg2YLZitin2LMg2YTYs9mHIOKAlCDYp9mB2KrYrSDYp9mE2YXZg9iq2KjYqSDZiNin2LPZg9ix2YjZhCcsMSkpO30KICAgZWxzZXsKICAgIGJvZHkuYXBwZW5kQ2hpbGQocm93KCfZhtiv2KfYodin2KogeWtQYWdlTG9jaycsU3RyaW5nKHMubGspLDEpKTsKICAgIGJvZHkuYXBwZW5kQ2hpbGQocm93KCfYp9mE2LXZgdit2Kkgc2Nyb2xsWSDCtyBIL0MnLHMuc3krJyDCtyAnK3Muc2grJy8nK3MuY2gsMSkpOwogICAgYm9keS5hcHBlbmRDaGlsZChyb3coJ292ZXJmbG93IGh0bWwgfCBib2R5JyxzLmhvKycgfCAnK3MuYm8sMSkpOwogICAgYm9keS5hcHBlbmRDaGlsZChyb3coJ21haW4gcGFkZGluZ0JvdHRvbScscy5tcCwxKSk7CiAgICBib2R5LmFwcGVuZENoaWxkKHJvdygn2KfZhNmH2YrYr9ixIHJlY3QnLFN0cmluZyhzLmhiKSwxKSk7CiAgICBib2R5LmFwcGVuZENoaWxkKHJvdygn2KfZhNmH2YrYr9ixIHBvcyDCtyB6IMK3IGJnJyxzLmhwKycgwrcgJytzLmh6KycgwrcgJytzLmhnLDEpKTsKICAgIGJvZHkuYXBwZW5kQ2hpbGQocm93KCfYp9mE2YfZitiv2LEgb3ZlcmZsb3cgwrcgaXNvIMK3IHRmJyxzLmhvMisnIMK3ICcrcy5oaSsnIMK3ICcrcy5odCwxKSk7CiAgICBib2R5LmFwcGVuZENoaWxkKHJvdygn2KfZhNmH2YrYr9ixIHdpbGwtY2hhbmdlJyxzLmh3fHwnLScsMSkpOwogICAgYm9keS5hcHBlbmRDaGlsZChyb3coJ9in2YTYtNmK2KogcmVjdCDCtyBzY3JvbGxUb3AnLFN0cmluZyhzLnJiKSsnIMK3ICcrcy5ycywxKSk7CiAgICBib2R5LmFwcGVuZENoaWxkKHJvdygn2KfZhNi02YrYqiBvdi15IMK3IHNjcm9sbGluZyDCtyBwYWQnLHMucm8rJyDCtyAnK3MucncrJyDCtyAnK3MucnAsMSkpOwogICAgYm9keS5hcHBlbmRDaGlsZChyb3coJ9in2YTYtNmK2KogdHJhbnNmb3JtIMK3IGJnJyxzLnJ0KycgwrcgJytzLnJnLDEpKTsKICAgIGJvZHkuYXBwZW5kQ2hpbGQocm93KCfYo9mI2YQg2LXZgSByZWN0JyxTdHJpbmcocy5mYiksMSkpOwogICAgYm9keS5hcHBlbmRDaGlsZChyb3coJ9in2YTYtdmBIHBvcyDCtyB6IMK3IHRmJyxzLmZwKycgwrcgJytzLmZ6KycgwrcgJytzLmZ0LDEpKTsKICAgIGJvZHkuYXBwZW5kQ2hpbGQocm93KCfYp9mE2LXZgSBiZyDCtyBvcGFjaXR5JyxzLmZnKycgwrcgJytzLmZvLDEpKTsKICAgIGJvZHkuYXBwZW5kQ2hpbGQocm93KCdlbGVtZW50RnJvbVBvaW50ICjZiNiz2Lcv2LTZhdin2YQv2KrYrdiqKScscy5wMSsnIHwgJytzLnAyKycgfCAnK3MucDMsMSkpOwogICAgYm9keS5hcHBlbmRDaGlsZChsZWdlbmQoJ9ii2K7YsSDYp9mE2YLZitin2LPYp9iqIOKAlCDZhtmI2Lkgwrcg2YjZgtiqIMK3IHNjcm9sbFRvcCDCtyDZh9mK2K/YsSDCtyDYtdmBJykpOwogICAgZm9yKHZhciB6aT1kZy5zYW1wbGVzLmxlbmd0aC0xO3ppPj0wO3ppLS0pe3ZhciB6PWRnLnNhbXBsZXNbemldOwogICAgIGJvZHkuYXBwZW5kQ2hpbGQocm93KHoudysnIMK3ICcrei50KydtcycsJ3N0Jyt6LnJzKycgwrcgaCcrei5oYisnIMK3IGYnK3ouZmIsMSkpO30KICAgfX1jYXRjaChfZSl7fQoiIiIpCmFuY2hvciA9ICIgIGJvZHkuYXBwZW5kQ2hpbGQoc2VjKCfYp9mE2KPYrti32KfYoScpKTsiCmlmICfYtNmK2Kog2KfZhNmF2YPYqtio2KknIG5vdCBpbiBzOgogICAgaWYgcy5jb3VudChhbmNob3IpICE9IDE6IHJhaXNlIFN5c3RlbUV4aXQoJ0ZBSUw6IGZhdWx0cyBhbmNob3IgY291bnQgJWQnICUgcy5jb3VudChhbmNob3IpKQogICAgcyA9IHMucmVwbGFjZShhbmNob3IsIFNFQyArIGFuY2hvciwgMSk7IGxvZy5hcHBlbmQoJ2ZhdWx0cyBzZWN0aW9uIGFkZGVkJykKZWxzZToKICAgIGxvZy5hcHBlbmQoJ2ZhdWx0cyBzZWN0aW9uOiBhbHJlYWR5JykKCmlmIHMgIT0gb3JpZzoKICAgIGlvLm9wZW4oUCwgJ3cnLCBlbmNvZGluZz0ndXRmLTgnLCBuZXdsaW5lPScnKS53cml0ZShzKQpwcmludCgnUEFUQ0hFRCcgaWYgcyAhPSBvcmlnIGVsc2UgJ1VOQ0hBTkdFRCcpCmZvciBsIGluIGxvZzogcHJpbnQoJyAtJywgbCkK' | base64 -d > /tmp/diagfix.py
test -s /tmp/diagfix.py || { echo "diagfix.py did not decode"; exit 1; }
python3 /tmp/diagfix.py src/app/src/main/assets/www/index.html
W3=src/app/src/main/assets/www/index.html
grep -q 'id="yk-diag-js"' $W3 || { echo "diag: sampler missing"; exit 1; }
grep -q 'window.__ykDiagLK' $W3 || { echo "diag: ykPageLock counter missing"; exit 1; }
grep -q 'شيت المكتبة' $W3 || { echo "diag: faults section missing"; exit 1; }
echo "diag verified: sheet sampler + faults section"

)

# ---- b551 fixes (theme colours, list on the sheet, scroll position, page lock, diag gate, row shape)
(
printf '%s' 'IyAtKi0gY29kaW5nOiB1dGYtOCAtKi0KIiIiYjU1MTogYjU1MCBmaXhlcyBwbHVzIHRoZW1lIGNvbG91cnMgdGFrZW4gZnJvbSB0aGUgYXBwIHZhcmlhYmxlcy4KCjEuIFBhZ2UgbG9jayBpcyBpZGVtcG90ZW50IChubyBjbGFzcyB0b2dnbGUgLyBzY3JvbGxUbyBldmVyeSAzMDBtcykuCjIuIHlrU0Igc3RvcHMgcmUtaW5zZXJ0aW5nIHRoZSBzY3JvbGwgYm94LCB3aGljaCByZXNldCB0aGUgc2hlZXQgc2Nyb2xsIHBvc2l0aW9uLgozLiBMaWJyYXJ5IHJvdyBnYXAgNHB4IC0+IDZweCAobWF0Y2hlcyB0aGUgcXVldWUgcm93KS4KNC4gTGlicmFyeSByb3cgYnV0dG9ucyAyOHgyOCAtPiAzMHgzNiAobWF0Y2hlcyB0aGUgcXVldWUgcm93J3MgYnV0dG9uIGJveCkuCjUuIFNoZWV0IGRpYWdub3N0aWNzIHN0YXkgaW4gdGhlIGNvZGUgYnV0IGRvIG5vdGhpbmcgdW5sZXNzIHlrLWRpYWc9MS4KIiIiCmltcG9ydCBpbywgc3lzCgpQID0gc3lzLmFyZ3ZbMV0gaWYgbGVuKHN5cy5hcmd2KSA+IDEgZWxzZSAnc3JjL2FwcC9zcmMvbWFpbi9hc3NldHMvd3d3L2luZGV4Lmh0bWwnCnMgPSBpby5vcGVuKFAsIGVuY29kaW5nPSd1dGYtOCcpLnJlYWQoKQpvcmlnID0gcwoKZGVmIHN1YihvbGQsIG5ldywgbGFiZWwpOgogICAgZ2xvYmFsIHMKICAgIG4gPSBzLmNvdW50KG9sZCkKICAgIGlmIG4gIT0gMToKICAgICAgICByYWlzZSBTeXN0ZW1FeGl0KCdGQUlMICVzOiBhbmNob3IgY291bnQgJWQnICUgKGxhYmVsLCBuKSkKICAgIHMgPSBzLnJlcGxhY2Uob2xkLCBuZXcsIDEpCiAgICBwcmludCgnb2snLCBsYWJlbCkKCiMgMS4gcGFnZSBsb2NrIGlkZW1wb3RlbnQKc3ViKCd0cnl7ZG9jdW1lbnQuZG9jdW1lbnRFbGVtZW50LmNsYXNzTGlzdC50b2dnbGUoInlrLWxpYm9wZW4iLG9uKTtpZihvbil3aW5kb3cuc2Nyb2xsVG8oMCwwKX1jYXRjaChfKXt9JywKICAgICd0cnl7dmFyIEg9ZG9jdW1lbnQuZG9jdW1lbnRFbGVtZW50O2lmKEguY2xhc3NMaXN0LmNvbnRhaW5zKCJ5ay1saWJvcGVuIikhPT1vbil7SC5jbGFzc0xpc3QudG9nZ2xlKCJ5ay1saWJvcGVuIixvbik7aWYob24pd2luZG93LnNjcm9sbFRvKDAsMCl9fWNhdGNoKF8pe30nLAogICAgJ3BhZ2UgbG9jayBpZGVtcG90ZW50JykKCiMgMi4geWtTQiBtdXN0IG5vdCByZS1pbnNlcnQgYW4gZXhpc3RpbmcgYm94CnN1YignZnVuY3Rpb24geWtTQihyKXt0cnl7aWYoIXIpcmV0dXJuIG51bGw7dmFyIGI9ZG9jdW1lbnQuZ2V0RWxlbWVudEJ5SWQoInlrLWxzY3JvbGwiKTtpZighYil7Yj1kb2N1bWVudC5jcmVhdGVFbGVtZW50KCJkaXYiKTtiLmlkPSJ5ay1sc2Nyb2xsIjtyLmFwcGVuZENoaWxkKGIpfWlmKGIucGFyZW50Tm9kZSE9PXIpci5hcHBlbmRDaGlsZChiKTt2YXIgaD1kb2N1bWVudC5nZXRFbGVtZW50QnlJZCgieWstbGhhbmRsZSIpO2lmKGgmJmgucGFyZW50Tm9kZT09PXImJmIucHJldmlvdXNFbGVtZW50U2libGluZyE9PWgpci5pbnNlcnRCZWZvcmUoYixoLm5leHRTaWJsaW5nKTtyZXR1cm4gYn1jYXRjaChfKXtyZXR1cm4gcn19JywKICAgICdmdW5jdGlvbiB5a1NCKHIpe3RyeXtpZighcilyZXR1cm4gbnVsbDt2YXIgYj1kb2N1bWVudC5nZXRFbGVtZW50QnlJZCgieWstbHNjcm9sbCIpO2lmKGIpe2lmKGIucGFyZW50Tm9kZSE9PXIpci5hcHBlbmRDaGlsZChiKTtyZXR1cm4gYn1iPWRvY3VtZW50LmNyZWF0ZUVsZW1lbnQoImRpdiIpO2IuaWQ9InlrLWxzY3JvbGwiO3IuYXBwZW5kQ2hpbGQoYik7cmV0dXJuIGJ9Y2F0Y2goXyl7cmV0dXJuIHJ9fScsCiAgICAneWtTQiBpZGVtcG90ZW50JykKCiMgNS4gZGlhZ25vc3RpY3MgZ2F0ZWQgb2ZmCnN1YignaWYod2luZG93Ll9feWtEaWFnUmVhZHkpcmV0dXJuOyB3aW5kb3cuX195a0RpYWdSZWFkeT0xOycsCiAgICAnaWYod2luZG93Ll9feWtEaWFnUmVhZHkpcmV0dXJuOyB3aW5kb3cuX195a0RpYWdSZWFkeT0xO1xud2luZG93Ll9feWtEaWFnT249ZmFsc2U7dHJ5e3dpbmRvdy5fX3lrRGlhZ09uPWxvY2FsU3RvcmFnZS5nZXRJdGVtKCJ5ay1kaWFnIik9PT0iMSJ9Y2F0Y2goXyl7fScsCiAgICAnZGlhZyBmbGFnJykKc3ViKCJkb2N1bWVudC5hZGRFdmVudExpc3RlbmVyKCdzY3JvbGwnLGZ1bmN0aW9uKCl7c2FtcGxlKCdzY3JvbGwnKX0sdHJ1ZSk7IiwKICAgICJkb2N1bWVudC5hZGRFdmVudExpc3RlbmVyKCdzY3JvbGwnLGZ1bmN0aW9uKCl7aWYod2luZG93Ll9feWtEaWFnT24pc2FtcGxlKCdzY3JvbGwnKX0sdHJ1ZSk7IiwKICAgICdkaWFnIHNjcm9sbCBsaXN0ZW5lciBnYXRlZCcpCnN1Yigic2V0SW50ZXJ2YWwoZnVuY3Rpb24oKXt2YXIgbD1kb2N1bWVudC5nZXRFbGVtZW50QnlJZCgndC1saWInKTtpZihsJiYhbC5oaWRkZW4pc2FtcGxlKCd0aWNrJyl9LDQwMCk7IiwKICAgICJzZXRJbnRlcnZhbChmdW5jdGlvbigpe2lmKCF3aW5kb3cuX195a0RpYWdPbilyZXR1cm47dmFyIGw9ZG9jdW1lbnQuZ2V0RWxlbWVudEJ5SWQoJ3QtbGliJyk7aWYobCYmIWwuaGlkZGVuKXNhbXBsZSgndGljaycpfSw0MDApOyIsCiAgICAnZGlhZyB0aWNrIGdhdGVkJykKCiMgMyArIDQuIGxpYnJhcnkgcm93IHNoYXBlLCBhcHBlbmRlZCBsYXN0IHNvIGl0IHdpbnMgdGhlIGNhc2NhZGUKQ1NTID0gKCc8c3R5bGUgaWQ9InlrLWI1NTAtY3NzIj5cbicKICAgICAgICcvKiBMaWJyYXJ5IHJvd3MgbWF0Y2ggdGhlIHF1ZXVlIHJvdzogc2FtZSA2cHggZ2FwLCBzYW1lIDMweDM2IGJ1dHRvbiBib3guICovXG4nCiAgICAgICAnaHRtbCBib2R5ICNsaXN0IGxpe2dhcDo2cHghaW1wb3J0YW50fVxuJwogICAgICAgJ2h0bWwgYm9keSAjdC1saWIjdC1saWIgI2xpc3QjbGlzdCBsaT4ueWtpYnt3aWR0aDozMHB4IWltcG9ydGFudDtoZWlnaHQ6MzZweCFpbXBvcnRhbnQ7JwogICAgICAgJ21pbi13aWR0aDozMHB4IWltcG9ydGFudDttaW4taGVpZ2h0OjM2cHghaW1wb3J0YW50O21heC13aWR0aDozMHB4IWltcG9ydGFudDttYXgtaGVpZ2h0OjM2cHghaW1wb3J0YW50fVxuJwogICAgICAgJy8qIExpYnJhcnkgc2hlZXQgaGVhZGVyIG1hdGNoZXMgdGhlIHF1ZXVlIGNhcmQ6IHNhbWUgZ3JhZGllbnQsIHNhbWUgNDlweCBoZWFkZXIsICovXG4nCiAgICAgICAnLyogc2FtZSA0NHg1IHBpbGwsIHRpdGxlIDE0cHgvNzAwIGF0IDE1cHggZnJvbSB0aGUgdG9wIGFuZCAxNnB4IGZyb20gdGhlIGVkZ2UuICAgKi9cbicKICAgICAgICdodG1sIGJvZHkgI3QtbGliICN5ay1yZXNjYXJkI3lrLXJlc2NhcmR7YmFja2dyb3VuZDp2YXIoLS1jYXJkKSFpbXBvcnRhbnQ7YmFja2dyb3VuZC1pbWFnZTpub25lIWltcG9ydGFudH1cbicKICAgICAgICdodG1sIGJvZHkgI3QtbGliICN5ay1yZXNjYXJkI3lrLXJlc2NhcmQ+I3lrLWxoYW5kbGV7ZmxleDowIDAgNDlweCFpbXBvcnRhbnQ7aGVpZ2h0OjQ5cHghaW1wb3J0YW50OycKICAgICAgICdiYWNrZ3JvdW5kOnRyYW5zcGFyZW50IWltcG9ydGFudDtiYWNrZ3JvdW5kLWltYWdlOm5vbmUhaW1wb3J0YW50O3BhZGRpbmc6MCFpbXBvcnRhbnQ7b3ZlcmZsb3c6dmlzaWJsZSFpbXBvcnRhbnR9XG4nCiAgICAgICAnaHRtbCBib2R5ICN0LWxpYiAjeWstcmVzY2FyZCN5ay1yZXNjYXJkPiN5ay1saGFuZGxlOjpiZWZvcmV7Y29udGVudDpub25lIWltcG9ydGFudDtkaXNwbGF5Om5vbmUhaW1wb3J0YW50O2hlaWdodDowIWltcG9ydGFudH1cbicKICAgICAgICdodG1sIGJvZHkgI3QtbGliICN5ay1yZXNjYXJkI3lrLXJlc2NhcmQ+I3lrLWxoYW5kbGU6OmFmdGVye3RvcDoxMXB4IWltcG9ydGFudDtsZWZ0OjUwJSFpbXBvcnRhbnQ7JwogICAgICAgJ3RyYW5zZm9ybTp0cmFuc2xhdGUoLTUwJSwwKSFpbXBvcnRhbnQ7d2lkdGg6NDRweCFpbXBvcnRhbnQ7aGVpZ2h0OjVweCFpbXBvcnRhbnQ7Ym9yZGVyLXJhZGl1czozcHghaW1wb3J0YW50OycKICAgICAgICdiYWNrZ3JvdW5kOnZhcigtLWxpbmUsIzg4OCkhaW1wb3J0YW50O29wYWNpdHk6LjchaW1wb3J0YW50fVxuJwogICAgICAgJ2h0bWwgYm9keSAjdC1saWIgI3lrLXJlc2NhcmQjeWstcmVzY2FyZD4jeWstbGhhbmRsZT4jeWstbHRpdGxle3Bvc2l0aW9uOmFic29sdXRlIWltcG9ydGFudDsnCiAgICAgICAndG9wOjE1cHghaW1wb3J0YW50O3JpZ2h0OjE2cHghaW1wb3J0YW50O2xlZnQ6YXV0byFpbXBvcnRhbnQ7aGVpZ2h0OjIycHghaW1wb3J0YW50O2xpbmUtaGVpZ2h0OjIycHghaW1wb3J0YW50OycKICAgICAgICd0cmFuc2Zvcm06bm9uZSFpbXBvcnRhbnQ7Zm9udC1zaXplOjE0cHghaW1wb3J0YW50O2ZvbnQtd2VpZ2h0OjcwMCFpbXBvcnRhbnQ7bWFyZ2luOjAhaW1wb3J0YW50O3BhZGRpbmc6MCFpbXBvcnRhbnR9XG4nCiAgICAgICAnaHRtbCBib2R5ICN0LWxpYiAjeWstcmVzY2FyZCN5ay1yZXNjYXJkPiN5ay1sc2Nyb2xse3BhZGRpbmc6MCAxNnB4IWltcG9ydGFudDtiYWNrZ3JvdW5kOnRyYW5zcGFyZW50IWltcG9ydGFudDsnCiAgICAgICAnYmFja2dyb3VuZC1pbWFnZTpub25lIWltcG9ydGFudH1cbicKICAgICAgICcvKiB0aGUgbGlzdCBzaXRzIG9uIHRoZSBzaGVldCBpdHNlbGYsIGxpa2UgI3FsIG9uIHRoZSBxdWV1ZSBjYXJkOiBubyBpbm5lciBib3gsIG5vIGZyYW1lICovXG4nCiAgICAgICAnaHRtbCBib2R5ICN0LWxpYiAjbGlzdHtiYWNrZ3JvdW5kOnRyYW5zcGFyZW50IWltcG9ydGFudDtiYWNrZ3JvdW5kLWltYWdlOm5vbmUhaW1wb3J0YW50O2JvcmRlcjowIWltcG9ydGFudDsnCiAgICAgICAnYm94LXNoYWRvdzpub25lIWltcG9ydGFudDtib3JkZXItcmFkaXVzOjAhaW1wb3J0YW50O3BhZGRpbmc6MCFpbXBvcnRhbnQ7bWFyZ2luOjAhaW1wb3J0YW50fVxuJwogICAgICAgJ2h0bWwgYm9keSAjdC1saWIgI2xpc3QjbGlzdD5saTpub3QoLmN1cil7YmFja2dyb3VuZC1jb2xvcjp0cmFuc3BhcmVudCFpbXBvcnRhbnR9XG4nCiAgICAgICAnPC9zdHlsZT5cbicpCmlmICdpZD0ieWstYjU1MC1jc3MiJyBub3QgaW4gczoKICAgIGkgPSBzLnJmaW5kKCc8L2JvZHk+JykKICAgIGlmIGkgPCAwOgogICAgICAgIHJhaXNlIFN5c3RlbUV4aXQoJ0ZBSUw6IG5vIDwvYm9keT4nKQogICAgcyA9IHNbOmldICsgQ1NTICsgc1tpOl0KICAgIHByaW50KCdvayBsaWJyYXJ5IHJvdyBzaGFwZSBjc3MnKQoKaWYgcyA9PSBvcmlnOgogICAgcmFpc2UgU3lzdGVtRXhpdCgnRkFJTDogbm90aGluZyBjaGFuZ2VkJykKCmlvLm9wZW4oUCwgJ3cnLCBlbmNvZGluZz0ndXRmLTgnLCBuZXdsaW5lPScnKS53cml0ZShzKQpmb3IgbSBpbiBbJ2JhY2tncm91bmQ6dmFyKC0tY2FyZCkhaW1wb3J0YW50JywnI2xpc3QjbGlzdD5saTpub3QoLmN1ciknLCdpZihILmNsYXNzTGlzdC5jb250YWlucygieWstbGlib3BlbiIpIT09b24pJywgJ2lmKGIpe2lmKGIucGFyZW50Tm9kZSE9PXIpci5hcHBlbmRDaGlsZChiKTtyZXR1cm4gYn0nLAogICAgICAgICAgJ2lkPSJ5ay1iNTUwLWNzcyInLCAnX195a0RpYWdPbicsICdnYXA6NnB4IWltcG9ydGFudCcsICdoZWlnaHQ6MzZweCFpbXBvcnRhbnQnXToKICAgIGlmIG0gbm90IGluIHM6CiAgICAgICAgcmFpc2UgU3lzdGVtRXhpdCgnRkFJTCB2ZXJpZnk6IG1pc3NpbmcgJyArIG0pCnByaW50KCdiNTUwIHBhdGNoZXMgYXBwbGllZCBhbmQgdmVyaWZpZWQnKQo=' | base64 -d > /tmp/b551.py
test -s /tmp/b551.py || { echo "b551.py did not decode"; exit 1; }
python3 /tmp/b551.py src/app/src/main/assets/www/index.html
W5=src/app/src/main/assets/www/index.html
grep -q 'if(H.classList.contains("yk-libopen")!==on)' $W5 || { echo "b550: page lock not idempotent"; exit 1; }
grep -q 'if(b){if(b.parentNode!==r)r.appendChild(b);return b}' $W5 || { echo "b550: ykSB not idempotent"; exit 1; }
grep -q 'id="yk-b550-css"' $W5 || { echo "b550: row css missing"; exit 1; }
grep -q '__ykDiagOn' $W5 || { echo "b550: diag gate missing"; exit 1; }
echo "b550 verified"

)

# ---- b552 library sheet handle (same distance from the sheet edge as the queue card)
(
printf '%s' 'IyAtKi0gY29kaW5nOiB1dGYtOCAtKi0KIiIiYjU1MjogbGlicmFyeSBzaGVldCBoYW5kbGUgc2l0cyBhdCB0aGUgc2FtZSBkaXN0YW5jZSBmcm9tIHRoZSBzaGVldCBlZGdlIGFzIHRoZSBxdWV1ZSBjYXJkLgoKTWVhc3VyZWQgb24gdGhlIHF1ZXVlIGNhcmQgKHRoZSByZWZlcmVuY2UpOiBib3JkZXIgMXB4ICsgcGFkZGluZyAxNnB4LCB0aXRsZSBsaW5lIDIyLjRweCwKc28gdGhlIDVweCBwaWxsJ3MgdG9wIGVkZ2UgaXMgMTcgKyAoMjIuNC01KS8yID0gMjUuN3B4IGJlbG93IHRoZSBzaGVldCBlZGdlLCBhbmQgdGhlIGxpc3QKc3RhcnRzIDEgKyAxNiArIDIyLjQgKyAxMCA9IDQ5LjRweCBiZWxvdyBpdC4gVGhlIGxpYnJhcnkgc2hlZXQgaGFkIHRoZSBwaWxsIGF0IDEycHggYW5kIHRoZQpsaXN0IGF0IDUwcHguIE9ubHkgdGhlIHBpbGwncyBkaXN0YW5jZSBhbmQgdGhlIGhlYWRlciBoZWlnaHQgY2hhbmdlLgoiIiIKaW1wb3J0IGlvLCBzeXMKClAgPSBzeXMuYXJndlsxXSBpZiBsZW4oc3lzLmFyZ3YpID4gMSBlbHNlICdzcmMvYXBwL3NyYy9tYWluL2Fzc2V0cy93d3cvaW5kZXguaHRtbCcKcyA9IGlvLm9wZW4oUCwgZW5jb2Rpbmc9J3V0Zi04JykucmVhZCgpCm9yaWcgPSBzCgpkZWYgc3ViKG9sZCwgbmV3LCBsYWJlbCk6CiAgICBnbG9iYWwgcwogICAgbiA9IHMuY291bnQob2xkKQogICAgaWYgbiAhPSAxOgogICAgICAgIHJhaXNlIFN5c3RlbUV4aXQoJ0ZBSUwgJXM6IGFuY2hvciBjb3VudCAlZCcgJSAobGFiZWwsIG4pKQogICAgcyA9IHMucmVwbGFjZShvbGQsIG5ldywgMSkKICAgIHByaW50KCdvaycsIGxhYmVsKQoKIyAxLiBoZWFkZXIgYmxvY2s6IHNoZWV0IGVkZ2UgLT4gbGlzdCA9IDFweCBib3JkZXIgKyA0OC40cHggaGFuZGxlID0gNDkuNHB4IChzYW1lIGFzIHRoZSBxdWV1ZSBjYXJkKQpzdWIoJz4jeWstbGhhbmRsZXtmbGV4OjAgMCA0OXB4IWltcG9ydGFudDtoZWlnaHQ6NDlweCFpbXBvcnRhbnQ7JywKICAgICc+I3lrLWxoYW5kbGV7ZmxleDowIDAgNDguNHB4IWltcG9ydGFudDtoZWlnaHQ6NDguNHB4IWltcG9ydGFudDsnLAogICAgJ2hhbmRsZSBoZWlnaHQgNDkgLT4gNDguNCcpCgojIDIuIHBpbGw6IDI1LjdweCBiZWxvdyB0aGUgc2hlZXQgZWRnZSwgaS5lLiAyNC43cHggYmVsb3cgdGhlIGhhbmRsZSB0b3AgKHRoZSBoYW5kbGUgc3RhcnRzIGFmdGVyIHRoZSAxcHggYm9yZGVyKQpzdWIoJz4jeWstbGhhbmRsZTo6YWZ0ZXJ7dG9wOjExcHghaW1wb3J0YW50OycsCiAgICAnPiN5ay1saGFuZGxlOjphZnRlcnt0b3A6MjQuN3B4IWltcG9ydGFudDsnLAogICAgJ3BpbGwgdG9wIDExIC0+IDI0LjcnKQoKIyAzLiB0aXRsZTogMTdweCBiZWxvdyB0aGUgc2hlZXQgZWRnZSAoMTZweCBpbnNpZGUgdGhlIGhhbmRsZSksIHNhbWUgMjIuNHB4IGxpbmUgYm94IGFzIHRoZSBxdWV1ZSB0aXRsZQpzdWIoJz4jeWstbHRpdGxle3Bvc2l0aW9uOmFic29sdXRlIWltcG9ydGFudDt0b3A6MTVweCFpbXBvcnRhbnQ7cmlnaHQ6MTZweCFpbXBvcnRhbnQ7bGVmdDphdXRvIWltcG9ydGFudDtoZWlnaHQ6MjJweCFpbXBvcnRhbnQ7bGluZS1oZWlnaHQ6MjJweCFpbXBvcnRhbnQ7JywKICAgICc+I3lrLWx0aXRsZXtwb3NpdGlvbjphYnNvbHV0ZSFpbXBvcnRhbnQ7dG9wOjE2cHghaW1wb3J0YW50O3JpZ2h0OjE2cHghaW1wb3J0YW50O2xlZnQ6YXV0byFpbXBvcnRhbnQ7aGVpZ2h0OjIyLjRweCFpbXBvcnRhbnQ7bGluZS1oZWlnaHQ6MjIuNHB4IWltcG9ydGFudDsnLAogICAgJ3RpdGxlIHRvcCAxNSAtPiAxNiwgbGluZSBib3ggMjIuNCcpCgppZiBzID09IG9yaWc6CiAgICByYWlzZSBTeXN0ZW1FeGl0KCdGQUlMOiBub3RoaW5nIGNoYW5nZWQnKQppby5vcGVuKFAsICd3JywgZW5jb2Rpbmc9J3V0Zi04JywgbmV3bGluZT0nJykud3JpdGUocykKZm9yIG0gaW4gWydmbGV4OjAgMCA0OC40cHghaW1wb3J0YW50O2hlaWdodDo0OC40cHghaW1wb3J0YW50JywgJzo6YWZ0ZXJ7dG9wOjI0LjdweCFpbXBvcnRhbnQnLAogICAgICAgICAgJ3RvcDoxNnB4IWltcG9ydGFudDtyaWdodDoxNnB4IWltcG9ydGFudDtsZWZ0OmF1dG8haW1wb3J0YW50O2hlaWdodDoyMi40cHghaW1wb3J0YW50O2xpbmUtaGVpZ2h0OjIyLjRweCFpbXBvcnRhbnQnXToKICAgIGlmIG0gbm90IGluIHM6CiAgICAgICAgcmFpc2UgU3lzdGVtRXhpdCgnRkFJTCB2ZXJpZnk6IG1pc3NpbmcgJyArIG0pCnByaW50KCdiNTUyIGhhbmRsZSBwYXRjaCBhcHBsaWVkIGFuZCB2ZXJpZmllZCcpCg==' | base64 -d > /tmp/b552.py
test -s /tmp/b552.py || { echo "b552.py did not decode"; exit 1; }
python3 /tmp/b552.py src/app/src/main/assets/www/index.html
W6=src/app/src/main/assets/www/index.html
grep -q 'flex:0 0 48.4px!important;height:48.4px!important' $W6 || { echo "b552: handle height missing"; exit 1; }
grep -q '::after{top:24.7px!important' $W6 || { echo "b552: pill top missing"; exit 1; }
grep -q 'height:22.4px!important;line-height:22.4px!important' $W6 || { echo "b552: title line box missing"; exit 1; }
echo "b552 verified: pill 25.7px and list 49.4px below the sheet edge, same as the queue card"

)

# ---- b553 quiet fixes (log writes, stats reflow, sheet overscroll, non-sticky header)
(
printf '%s' 'IyAtKi0gY29kaW5nOiB1dGYtOCAtKi0KIiIiYjU1MyAoYW5jaG9yLWZyZWUpOiB0aHJlZSBmaXhlcyB0aGF0IGNoYW5nZSBub3RoaW5nIHRoZSB1c2VyIGNhbiBzZWUuCgoxLiBUaGUgZmF1bHQgbG9nICgneWstZGJnJykgaXMgd3JpdHRlbiB0byBzdG9yYWdlIGF0IG1vc3Qgb25jZSBldmVyeSAycyBpbnN0ZWFkIG9mIG9uIGV2ZXJ5IGxpbmUKICAgKHBsdXMgb25lIGxhc3QgZmx1c2ggd2hlbiB0aGUgYXBwIGhpZGVzIG9yIGNsb3NlcykuIFRoZSBsb2cgaXRzZWxmIGlzIHVuY2hhbmdlZC4KMi4gVGhlIHN0YXRzIHNjcmVlbiBubyBsb25nZXIgZm9yY2VzIGEgc3luY2hyb25vdXMgbGF5b3V0IG9uIGV2ZXJ5IDNzIHJlZnJlc2ggd2hlbiBub3RoaW5nIGNoYW5nZWQuCjMuIFRoZSBwYWdlIGNhbm5vdCBvdmVyc2Nyb2xsIHdoaWxlIHRoZSBsaWJyYXJ5IHNoZWV0IGlzIG9wZW4sIGFuZCB0aGUgc2hlZXQgaGVhZGVyIGlzIG5vIGxvbmdlcgogICBwb3NpdGlvbjpzdGlja3kgKGl0IHNpdHMgb3V0c2lkZSB0aGUgc2Nyb2xsIGJveCwgc28gc3RpY2t5IGJvdWdodCBub3RoaW5nKS4KCkV2ZXJ5dGhpbmcgaXMgYXBwZW5kZWQgYXMgb25lIHNjcmlwdCArIG9uZSBzdHlsZSBibG9jaywgc28gaXQgZG9lcyBub3QgZGVwZW5kIG9uIGFueSBleGlzdGluZwptYXJrdXAgdGV4dC4KIiIiCmltcG9ydCBpbywgc3lzCgpQID0gc3lzLmFyZ3ZbMV0gaWYgbGVuKHN5cy5hcmd2KSA+IDEgZWxzZSAnc3JjL2FwcC9zcmMvbWFpbi9hc3NldHMvd3d3L2luZGV4Lmh0bWwnCnMgPSBpby5vcGVuKFAsIGVuY29kaW5nPSd1dGYtOCcpLnJlYWQoKQppZiAnaWQ9InlrLWI1NTMtanMiJyBpbiBzOgogICAgcHJpbnQoJ2I1NTMgYWxyZWFkeSBhcHBsaWVkJykKICAgIHJhaXNlIFN5c3RlbUV4aXQoMCkKCkpTID0gJycnPHNjcmlwdCBpZD0ieWstYjU1My1qcyI+KGZ1bmN0aW9uKCl7CnRyeXsKICAvKiAxLiB0aHJvdHRsZSB0aGUgZmF1bHQtbG9nIHN0b3JhZ2Ugd3JpdGU6IGF0IG1vc3Qgb25lIHBlciAycywgbGFzdCBvbmUgZmx1c2hlZCBvbiBoaWRlL2Nsb3NlICovCiAgdmFyIHByb3RvPVN0b3JhZ2UucHJvdG90eXBlLCBvcmlnPXByb3RvLnNldEl0ZW0sIGxhc3Q9MCwgcGVuZD1udWxsOwogIHByb3RvLnNldEl0ZW09ZnVuY3Rpb24oayx2KXsKICAgIGlmKGs9PT0neWstZGJnJyl7CiAgICAgIHZhciBuPURhdGUubm93KCk7CiAgICAgIGlmKG4tbGFzdDwyMDAwKXtwZW5kPVtrLHZdO3JldHVybjt9CiAgICAgIGxhc3Q9bjtwZW5kPW51bGw7CiAgICB9CiAgICByZXR1cm4gb3JpZy5hcHBseSh0aGlzLGFyZ3VtZW50cyk7CiAgfTsKICBmdW5jdGlvbiBmbHVzaCgpe2lmKHBlbmQpe3RyeXtvcmlnLmNhbGwobG9jYWxTdG9yYWdlLHBlbmRbMF0scGVuZFsxXSl9Y2F0Y2goXyl7fXBlbmQ9bnVsbH19CiAgdHJ5e2RvY3VtZW50LmFkZEV2ZW50TGlzdGVuZXIoJ3Zpc2liaWxpdHljaGFuZ2UnLGZ1bmN0aW9uKCl7aWYoZG9jdW1lbnQuaGlkZGVuKWZsdXNoKCl9KX1jYXRjaChfKXt9CiAgdHJ5e2FkZEV2ZW50TGlzdGVuZXIoJ3BhZ2VoaWRlJyxmbHVzaCl9Y2F0Y2goXyl7fQogIHdpbmRvdy5fX3lrU2V0SXRlbVc9MTsKfWNhdGNoKF8pe30KdHJ5ewogIC8qIDIuIG5vIGZvcmNlZCBsYXlvdXQgZnJvbSB0aGUgM3Mgc3RhdHMgcmVmcmVzaCB3aGVuIG5vdGhpbmcgY2hhbmdlZCAqLwogIHZhciBzYz1kb2N1bWVudC5nZXRFbGVtZW50QnlJZCgnc3RhdHNjJyk7CiAgaWYoc2MpewogICAgT2JqZWN0LmRlZmluZVByb3BlcnR5KHNjLCdvZmZzZXRIZWlnaHQnLHtjb25maWd1cmFibGU6dHJ1ZSxnZXQ6ZnVuY3Rpb24oKXtyZXR1cm4gMX19KTsKICAgIHdpbmRvdy5fX3lrTm9SZWZsb3c9MTsKICB9Cn1jYXRjaChfKXt9Cn0pKCk7PC9zY3JpcHQ+JycnCgpDU1MgPSAnJyc8c3R5bGUgaWQ9InlrLWI1NTMtY3NzIj4KLyogdGhlIHBhZ2UgbXVzdCBub3QgYm91bmNlIHdoaWxlIHRoZSBsaWJyYXJ5IHNoZWV0IGlzIG9wZW4gKi8KaHRtbC55ay1saWJvcGVuLGh0bWwueWstbGlib3BlbiBib2R5e292ZXJzY3JvbGwtYmVoYXZpb3IteTpjb250YWluIWltcG9ydGFudH0KLyogdGhlIHNoZWV0IGhlYWRlciBsaXZlcyBvdXRzaWRlIHRoZSBzY3JvbGwgYm94LCBzbyBpdCBkb2VzIG5vdCBuZWVkIHRvIGJlIHN0aWNreSAqLwpodG1sIGJvZHkgI3QtbGliICN5ay1saGFuZGxle3Bvc2l0aW9uOnJlbGF0aXZlIWltcG9ydGFudH0KPC9zdHlsZT4KJycnCgppID0gcy5yZmluZCgnPC9ib2R5PicpCmlmIGkgPCAwOgogICAgcmFpc2UgU3lzdGVtRXhpdCgnRkFJTDogbm8gPC9ib2R5PicpCnMgPSBzWzppXSArIENTUyArIEpTICsgc1tpOl0KaW8ub3BlbihQLCAndycsIGVuY29kaW5nPSd1dGYtOCcsIG5ld2xpbmU9JycpLndyaXRlKHMpCmZvciBtIGluIFsnaWQ9InlrLWI1NTMtanMiJywgJ2lkPSJ5ay1iNTUzLWNzcyInLCAnX195a1NldEl0ZW1XJywgJ19feWtOb1JlZmxvdycsCiAgICAgICAgICAnb3ZlcnNjcm9sbC1iZWhhdmlvci15OmNvbnRhaW4haW1wb3J0YW50JywgJyN5ay1saGFuZGxle3Bvc2l0aW9uOnJlbGF0aXZlIWltcG9ydGFudH0nXToKICAgIGlmIG0gbm90IGluIHM6CiAgICAgICAgcmFpc2UgU3lzdGVtRXhpdCgnRkFJTCB2ZXJpZnk6IG1pc3NpbmcgJyArIG0pCnByaW50KCdiNTUzIGFwcGxpZWQgYW5kIHZlcmlmaWVkIChsb2cgdGhyb3R0bGUsIG5vIGZvcmNlZCByZWZsb3csIG92ZXJzY3JvbGwgY29udGFpbmVkLCBoZWFkZXIgbm90IHN0aWNreSknKQo=' | base64 -d > /tmp/b553b.py
test -s /tmp/b553b.py || { echo "b553b.py did not decode"; exit 1; }
python3 /tmp/b553b.py src/app/src/main/assets/www/index.html
W7=src/app/src/main/assets/www/index.html
grep -q 'id="yk-b553-js"' $W7 || { echo "b553: log throttle missing"; exit 1; }
grep -q '__ykNoReflow' $W7 || { echo "b553: reflow guard missing"; exit 1; }
grep -q 'id="yk-b553-css"' $W7 || { echo "b553: css missing"; exit 1; }
grep -q 'overscroll-behavior-y:contain!important' $W7 || { echo "b553: overscroll missing"; exit 1; }
grep -q '#yk-lhandle{position:relative!important}' $W7 || { echo "b553: header still sticky"; exit 1; }
grep -q 'flex:0 0 48.4px!important;height:48.4px!important' $W7 || { echo "b552: handle geometry lost"; exit 1; }
echo "b553 verified: log writes every 2s, no forced reflow, page overscroll contained, header not sticky"

)

# ---- b555 scroll perf (player-control sync only on the player screen)
(
printf '%s' 'IyAtKi0gY29kaW5nOiB1dGYtOCAtKi0KIiIiYjU1NTogdGhlIDYwMCBtcyBwbGF5ZXItY29udHJvbCBzeW5jIG9ubHkgcnVucyB3aGlsZSB0aGUgcGxheWVyIHNjcmVlbiBpcyBvbi4KCk1lYXN1cmVkIG9uIGI1NTQgd2l0aCBldmVyeSB0aW1lciB3cmFwcGVkOiB0aGUgNjAwIG1zIHVwZCgpIGNhbGwgY29zdHMgNS40LTYuMyBtcyBwZXIgMyBzIG9uIHRoZQpsaWJyYXJ5IGFuZCBvbmxpbmUgc2NyZWVucywgd2hlcmUgaXRzIGJ1dHRvbnMgKGZhdm91cml0ZSAvIHNodWZmbGUgLyByZXBlYXQgLyBzcGVlZCkgYXJlIG5vdCBldmVuCm9uIHNjcmVlbiwgYW5kIGl0IGlzIHRoZSBzaW5nbGUgYmlnZ2VzdCBzb3VyY2Ugb2YgZ2V0Qm91bmRpbmdDbGllbnRSZWN0IGNhbGxzICgzNzQgcGVyIDMgcywgYWJvdXQKMTI1IGEgc2Vjb25kKS4gV2l0aCB0aGUgZ3VhcmQgaW5zdGFsbGVkIGl0IGRpc2FwcGVhcnMgZnJvbSB0aGUgY29zdCBsaXN0IG9uIHRob3NlIHR3byBzY3JlZW5zIGFuZApzdGlsbCBydW5zIG9uIHRoZSBwbGF5ZXIgc2NyZWVuICg1LjcgbXMgLyAzIHMgdGhlcmUpLgoKTm90aGluZyB2aXNpYmxlIGNoYW5nZXM6IHRoZSBjb250cm9scyBhcmUgc3luY2VkIGJlZm9yZSB0aGUgcGxheWVyIHNjcmVlbiBpcyBzaG93biBhZ2Fpbi4KIiIiCmltcG9ydCBpbywgc3lzCgpQID0gc3lzLmFyZ3ZbMV0gaWYgbGVuKHN5cy5hcmd2KSA+IDEgZWxzZSAnc3JjL2FwcC9zcmMvbWFpbi9hc3NldHMvd3d3L2luZGV4Lmh0bWwnCnMgPSBpby5vcGVuKFAsIGVuY29kaW5nPSd1dGYtOCcpLnJlYWQoKQppZiAnaWQ9InlrLWI1NTUtanMiJyBpbiBzOgogICAgcHJpbnQoJ2I1NTUgYWxyZWFkeSBhcHBsaWVkJykKICAgIHJhaXNlIFN5c3RlbUV4aXQoMCkKCkpTID0gJycnPHNjcmlwdCBpZD0ieWstYjU1NS1qcyI+KGZ1bmN0aW9uKCl7dHJ5ewogIGlmKHdpbmRvdy5fX3lrUGxheWVyT25seSlyZXR1cm47IHdpbmRvdy5fX3lrUGxheWVyT25seT0xOwogIHZhciBvPXdpbmRvdy5zZXRJbnRlcnZhbDsKICB3aW5kb3cuc2V0SW50ZXJ2YWw9ZnVuY3Rpb24oZm4sbXMpewogICAgaWYodHlwZW9mIGZuPT09J2Z1bmN0aW9uJyYmbXM9PT02MDAmJmZuLm5hbWU9PT0ndXBkJyl7CiAgICAgIHZhciBnPWZ1bmN0aW9uKCl7CiAgICAgICAgdmFyIHBsPWRvY3VtZW50LmdldEVsZW1lbnRCeUlkKCd0LXBsYXknKTsKICAgICAgICBpZihkb2N1bWVudC5oaWRkZW58fChwbCYmcGwuaGlkZGVuKSlyZXR1cm47CiAgICAgICAgcmV0dXJuIGZuLmFwcGx5KHRoaXMsYXJndW1lbnRzKTsKICAgICAgfTsKICAgICAgcmV0dXJuIG8oZyxtcyk7CiAgICB9CiAgICByZXR1cm4gby5hcHBseSh0aGlzLGFyZ3VtZW50cyk7CiAgfTsKfWNhdGNoKF8pe319KSgpOzwvc2NyaXB0PicnJwoKaSA9IHMucmZpbmQoJzwvaGVhZD4nKQppZiBpIDwgMDoKICAgIHJhaXNlIFN5c3RlbUV4aXQoJ0ZBSUw6IG5vIDwvaGVhZD4nKQpzID0gc1s6aV0gKyBKUyArIHNbaTpdCmlvLm9wZW4oUCwgJ3cnLCBlbmNvZGluZz0ndXRmLTgnLCBuZXdsaW5lPScnKS53cml0ZShzKQpmb3IgbSBpbiBbJ2lkPSJ5ay1iNTU1LWpzIicsICdfX3lrUGxheWVyT25seScsICJtcz09PTYwMCYmZm4ubmFtZT09PSd1cGQnIiwgImdldEVsZW1lbnRCeUlkKCd0LXBsYXknKSJdOgogICAgaWYgbSBub3QgaW4gczoKICAgICAgICByYWlzZSBTeXN0ZW1FeGl0KCdGQUlMIHZlcmlmeTogbWlzc2luZyAnICsgbSkKcHJpbnQoJ2I1NTUgYXBwbGllZCBhbmQgdmVyaWZpZWQgKDYwMG1zIHBsYXllciBzeW5jIGdhdGVkIHRvIHRoZSBwbGF5ZXIgc2NyZWVuKScpCg==' | base64 -d > /tmp/b555.py
test -s /tmp/b555.py || { echo "b555.py did not decode"; exit 1; }
python3 /tmp/b555.py src/app/src/main/assets/www/index.html
W8=src/app/src/main/assets/www/index.html
grep -q 'id="yk-b555-js"' $W8 || { echo "b555: guard missing"; exit 1; }
grep -q '__ykPlayerOnly' $W8 || { echo "b555: marker missing"; exit 1; }
grep -q "ms===600&&fn.name==='upd'" $W8 || { echo "b555: upd gate missing"; exit 1; }
grep -q 'flex:0 0 48.4px!important;height:48.4px!important' $W8 || { echo "b552: handle geometry lost"; exit 1; }
grep -q 'id="yk-b553-js"' $W8 || { echo "b553: fixes lost"; exit 1; }
echo "b555 verified: 600ms player sync runs only while the player screen is visible"

)

# ---- Heart pass only on changed nodes (library scroll freeze, b560)
(
cat > /tmp/heart_new.js <<'JSEOF'
 function fixText(n){
  var par=n.parentNode;if(!par||par.nodeType!==1)return;
  var v=n.nodeValue;if(!v||(v.indexOf(FI)<0&&v.indexOf(OU)<0))return;
  if(skip(par))return;
  if(par.querySelector&&par.querySelector('.yk-hv'))return;
  var parts=v.split(/([\u2665\u2661])/),frag=document.createDocumentFragment(),touched=false;
  for(var j=0;j<parts.length;j++){var pt=parts[j];
   if(pt===FI||pt===OU){touched=true;var sp=document.createElement('span');sp.className='yk-hv'+(pt===OU?' o':'');frag.appendChild(sp)}
   else if(pt)frag.appendChild(document.createTextNode(pt))}
  if(touched)par.replaceChild(frag,n);
 }
 function solo(p){
  if(!p||p.nodeType!==1)return;
  var hs=p.querySelectorAll('.yk-hv'),i;
  for(i=0;i<hs.length;i++){var par=hs[i].parentNode;
   if(par&&par.nodeType===1){var t=(par.textContent||'').trim();
    if(t===''){if(!hs[i].classList.contains('solo'))hs[i].classList.add('solo')}
    else if(hs[i].classList.contains('solo'))hs[i].classList.remove('solo')}}
 }
 function scan(root){
  if(!root||!root.isConnected)return;
  var el=root.nodeType===1?root:root.parentNode;
  if(!el||el.nodeType!==1||el.classList&&el.classList.contains('yk-hv'))return;
  if(root.nodeType===3){fixText(root)}
  else{
   var w=document.createTreeWalker(root,4,null),list=[],x;
   while((x=w.nextNode())){var s=x.nodeValue;if(s&&(s.indexOf(FI)>=0||s.indexOf(OU)>=0))list.push(x)}
   for(var i=0;i<list.length;i++)fixText(list[i]);
  }
  solo(el);if(el.parentNode&&el.parentNode.nodeType===1&&el.parentNode!==document.body)solo(el.parentNode);
 }
 function mark(n){if(!n||!n.isConnected)return;if(n.nodeType===1&&n.classList.contains('yk-hv'))return;try{scan(n)}catch(e){}}
 function run(){mark(document.body)}
 window.YKHeartAll=function(){try{run()}catch(e){}};
 function start(){
  try{new MutationObserver(function(ms){
   /* runs as a microtask, before the next paint: the old glyph is never drawn */
   var seen=new Set();
   for(var i=0;i<ms.length;i++){var m=ms[i];
    if(m.type==='characterData'){if(!seen.has(m.target)){seen.add(m.target);mark(m.target)}}
    else for(var j=0;j<m.addedNodes.length;j++){var n=m.addedNodes[j];if((n.nodeType===1||n.nodeType===3)&&!seen.has(n)){seen.add(n);mark(n)}}}
  }).observe(document.body,{childList:true,subtree:true,characterData:true})}catch(e){}
  run()}
JSEOF
python3 - <<'PYEOF'
import io
p='src/app/src/main/assets/www/index.html'
h=io.open(p,encoding='utf-8',newline='').read()
A=" function run(){\n  var all=document.querySelectorAll('body *'),i,e;"
E="\n if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();"
assert h.count(A)==1, 'heartall run() not found exactly once'
a=h.index(A); e=h.index(E,a)
new=io.open('/tmp/heart_new.js',encoding='utf-8').read().rstrip('\n')
h=h[:a]+new+h[e:]
io.open(p,'w',encoding='utf-8',newline='').write(h)
print('heartall rewritten: incremental, bytes',len(h))
PYEOF
W=src/app/src/main/assets/www/index.html
grep -q 'function fixText' $W || { echo 'heart fix not applied'; exit 1; }
grep -q "querySelectorAll('body \*'),i,e" $W && { echo 'old full-page heart pass still present'; exit 1; } || true

)

# ---- Frame recorder, expanded faults screen and app-language notification (TEST ONLY, b558)
(
printf '%s' 'aW1wb3J0IHN5cywgaW8KcCA9IHN5cy5hcmd2WzFdCnQgPSBpby5vcGVuKHAsIGVuY29kaW5nPSd1dGYtOCcpLnJlYWQoKQoKUkVDID0gcicnJzxzY3JpcHQgaWQ9InlrLWZycmVjLWpzIj4oZnVuY3Rpb24oKXsKaWYod2luZG93Ll9feWtGUilyZXR1cm47IHdpbmRvdy5fX3lrRlI9MTsKdmFyIEs9J3lrLWZyJyxNQVhFVj00MDsKdmFyIEZSPXtldjpbXSxuOjAsbWF4OjAsbjMzOjAsb246dHJ1ZX07CnRyeXt2YXIgcz1KU09OLnBhcnNlKGxvY2FsU3RvcmFnZS5nZXRJdGVtKEspfHwnbnVsbCcpOwogaWYocyYmdHlwZW9mIHM9PT0nb2JqZWN0Jyl7RlIuZXY9QXJyYXkuaXNBcnJheShzLmV2KT9zLmV2LnNsaWNlKC1NQVhFVik6W107RlIubj1zLm58fDA7RlIubWF4PXMubWF4fHwwO0ZSLm4zMz1zLm4zM3x8MDt9fWNhdGNoKF8pe30KdHJ5e2lmKGxvY2FsU3RvcmFnZS5nZXRJdGVtKCd5ay1mcicpPT09JzAnKUZSLm9uPWZhbHNlO31jYXRjaChfKXt9CnZhciBkaXJ0eT1mYWxzZSxzdj0wOwpmdW5jdGlvbiBzYXZlKCl7dHJ5e2xvY2FsU3RvcmFnZS5zZXRJdGVtKEssSlNPTi5zdHJpbmdpZnkoRlIpKTt9Y2F0Y2goXyl7fX0KZnVuY3Rpb24gaGhtbXNzKCl7dmFyIGQ9bmV3IERhdGUoKTtyZXR1cm4gKCcwJytkLmdldEhvdXJzKCkpLnNsaWNlKC0yKSsnOicrKCcwJytkLmdldE1pbnV0ZXMoKSkuc2xpY2UoLTIpKyc6JysoJzAnK2QuZ2V0U2Vjb25kcygpKS5zbGljZSgtMikrJy4nKygnMDAnK2QuZ2V0TWlsbGlzZWNvbmRzKCkpLnNsaWNlKC0zKTt9CnZhciBsYXN0U2Nyb2xsPTAsbGFzdFRvdWNoPTA7CnRyeXtkb2N1bWVudC5hZGRFdmVudExpc3RlbmVyKCdzY3JvbGwnLGZ1bmN0aW9uKCl7bGFzdFNjcm9sbD1EYXRlLm5vdygpO30sdHJ1ZSk7fWNhdGNoKF8pe30KdHJ5e2RvY3VtZW50LmFkZEV2ZW50TGlzdGVuZXIoJ3RvdWNobW92ZScsZnVuY3Rpb24oKXtsYXN0VG91Y2g9RGF0ZS5ub3coKTt9LHtjYXB0dXJlOnRydWUscGFzc2l2ZTp0cnVlfSk7fWNhdGNoKF8pe30KdHJ5e2RvY3VtZW50LmFkZEV2ZW50TGlzdGVuZXIoJ3BvaW50ZXJtb3ZlJyxmdW5jdGlvbigpe2xhc3RUb3VjaD1EYXRlLm5vdygpO30se2NhcHR1cmU6dHJ1ZSxwYXNzaXZlOnRydWV9KTt9Y2F0Y2goXyl7fQpmdW5jdGlvbiB2aXMoZWwpe2lmKCFlbClyZXR1cm4gMDt0cnl7dmFyIHI9ZWwuZ2V0Qm91bmRpbmdDbGllbnRSZWN0KCk7aWYoci53aWR0aDwyMHx8ci5oZWlnaHQ8MjApcmV0dXJuIDA7CiB2YXIgY3M9Z2V0Q29tcHV0ZWRTdHlsZShlbCk7aWYoY3MuZGlzcGxheT09PSdub25lJ3x8Y3MudmlzaWJpbGl0eT09PSdoaWRkZW4nfHxjcy5vcGFjaXR5PT09JzAnKXJldHVybiAwO3JldHVybiByLmhlaWdodDt9Y2F0Y2goXyl7cmV0dXJuIDA7fX0KdmFyIFRBQlM9Wyd0LWxpYicsJ3QtcGxheScsJ3Qtb25saW5lJywndC1zbmQnLCd0LWxvb2snXTsKZnVuY3Rpb24gc2NyZWVuKCl7dmFyIGI9Jy0nLGJoPTA7CiBmb3IodmFyIGk9MDtpPFRBQlMubGVuZ3RoO2krKyl7dmFyIGg9dmlzKGRvY3VtZW50LmdldEVsZW1lbnRCeUlkKFRBQlNbaV0pKTtpZihoPmJoKXtiaD1oO2I9JyMnK1RBQlNbaV07fX0KIHJldHVybiBiO30KZnVuY3Rpb24gc2hlZXQoKXt2YXIgcT0n2YXZgtmB2YjZhCcsc2NyPXNjcmVlbigpOwogdHJ5e3ZhciBoPWRvY3VtZW50LmRvY3VtZW50RWxlbWVudC5nZXRBdHRyaWJ1dGUoJ2RhdGEteWtsaWJzaGVldCcpOwogIHZhciBhPWRvY3VtZW50LmdldEVsZW1lbnRCeUlkKCd5ay1yZXNjYXJkJyk7CiAgaWYoaD09PScxJyYmYSYmdmlzKGEpPjEwJiZzY3IhPT0nI3QtbGliJylxPSfYtNmK2Kog2KfZhNmF2YPYqtio2KknOwogIHZhciBjPWRvY3VtZW50LnF1ZXJ5U2VsZWN0b3IoJyN0LXBsYXk+LmNhcmQ6bnRoLWNoaWxkKDIpJyk7CiAgaWYoYyYmYy5kYXRhc2V0JiZjLmRhdGFzZXQub3Blbj09PScxJylxPSfYtNmK2Kog2KfZhNmC2KfYptmF2KknO31jYXRjaChfKXt9CiByZXR1cm4gcTt9CnZhciBMSVNUUz1bJ2xpc3QnLCdxJywnb25xJywnZmxpc3QnLCdxbCddOwpmdW5jdGlvbiBsaXN0SW5mbygpewogdmFyIGJlc3Q9bnVsbCxiaD0wOwogZm9yKHZhciBpPTA7aTxMSVNUUy5sZW5ndGg7aSsrKXt2YXIgZT1kb2N1bWVudC5nZXRFbGVtZW50QnlJZChMSVNUU1tpXSk7dmFyIGg9dmlzKGUpO2lmKGg+Ymgpe2JoPWg7YmVzdD1lO319CiBpZighYmVzdClyZXR1cm57aWQ6Jy0nLGxlbjowLHJvdzonLSd9OwogdmFyIGxlbj0wLHJvdz0nLSc7CiB0cnl7bGVuPWJlc3QuY2hpbGRyZW4ubGVuZ3RoO3ZhciBidD1iZXN0LmdldEJvdW5kaW5nQ2xpZW50UmVjdCgpLnRvcCxiaT0tMSxiZT1udWxsOwogIGZvcih2YXIgaj0wO2o8bGVuO2orKyl7dmFyIGNoPWJlc3QuY2hpbGRyZW5bal07dmFyIHI9Y2guZ2V0Qm91bmRpbmdDbGllbnRSZWN0KCk7aWYoci5ib3R0b20+YnQrNCl7Ymk9ajtiZT1jaDticmVhazt9fQogIGlmKGJpPj0wKXt2YXIgdHg9KGJlLnRleHRDb250ZW50fHwnJykucmVwbGFjZSgvXHMrL2csJyAnKS50cmltKCkuc2xpY2UoMCwyMik7cm93PShiaSsxKSsnLycrbGVuKyh0eD8nICcrdHg6JycpO30KIH1jYXRjaChfKXt9CiByZXR1cm57aWQ6JyMnK2Jlc3QuaWQsbGVuOmxlbixyb3c6cm93fTsKfQpmdW5jdGlvbiByZWMobXMsc3JjKXsKIHRyeXsKICBpZihtczwzMylyZXR1cm47CiAgaWYobXM8NTApe0ZSLm4zMysrO3JldHVybjt9CiAgRlIubisrO0ZSLm4zMysrO2lmKG1zPkZSLm1heClGUi5tYXg9TWF0aC5yb3VuZChtcyk7CiAgdmFyIGxpPWxpc3RJbmZvKCksbm93PURhdGUubm93KCk7CiAgRlIuZXYucHVzaCh7dDpoaG1tc3MoKSxtczpNYXRoLnJvdW5kKG1zKSxzcmM6c3JjLHNjcjpzY3JlZW4oKSxzaDpzaGVldCgpLAogICBzYzoobm93LWxhc3RTY3JvbGw8MjUwfHxub3ctbGFzdFRvdWNoPDI1MCk/J9ij2YrZiNmHJzon2YTYoycsbGk6bGkuaWQsbGVuOmxpLmxlbixyb3c6bGkucm93fSk7CiAgd2hpbGUoRlIuZXYubGVuZ3RoPk1BWEVWKUZSLmV2LnNoaWZ0KCk7CiAgZGlydHk9dHJ1ZTtpZihub3ctc3Y+MzAwMCl7c3Y9bm93O3NhdmUoKTtkaXJ0eT1mYWxzZTt9CiB9Y2F0Y2goXyl7fQp9CndpbmRvdy5fX3lrRnJhbWVzPWZ1bmN0aW9uKCl7cmV0dXJuIEZSO307CnZhciBsYXN0VD0wOwp0cnl7KGZ1bmN0aW9uIHRpY2sodHMpewogIHRyeXtpZihGUi5vbiYmbGFzdFQmJnRzLWxhc3RUPjMzKXJlYyh0cy1sYXN0VCwncmFmJyk7fWNhdGNoKF8pe30KICBsYXN0VD10cztyZXF1ZXN0QW5pbWF0aW9uRnJhbWUodGljayk7Cn0pKCl9Y2F0Y2goXyl7fQp0cnl7aWYod2luZG93LlBlcmZvcm1hbmNlT2JzZXJ2ZXIpe25ldyBQZXJmb3JtYW5jZU9ic2VydmVyKGZ1bmN0aW9uKGwpe3RyeXtsLmdldEVudHJpZXMoKS5mb3JFYWNoKGZ1bmN0aW9uKGUpe3JlYyhlLmR1cmF0aW9uLCdsb25ndGFzaycpO30pO31jYXRjaChfKXt9fSkub2JzZXJ2ZSh7ZW50cnlUeXBlczpbJ2xvbmd0YXNrJ119KTt9fWNhdGNoKF8pe30KdHJ5e3NldEludGVydmFsKGZ1bmN0aW9uKCl7aWYoZGlydHkpe2RpcnR5PWZhbHNlO3NhdmUoKTt9fSw1MDAwKTt9Y2F0Y2goXyl7fQp0cnl7YWRkRXZlbnRMaXN0ZW5lcigncGFnZWhpZGUnLGZ1bmN0aW9uKCl7c2F2ZSgpO30pO31jYXRjaChfKXt9CmRvY3VtZW50LmFkZEV2ZW50TGlzdGVuZXIoJ3Zpc2liaWxpdHljaGFuZ2UnLGZ1bmN0aW9uKCl7aWYoZG9jdW1lbnQuaGlkZGVuKXNhdmUoKTt9KTsKd2luZG93Ll9feWtTdGF0ZT1mdW5jdGlvbigpewogdmFyIG91dD1bXTtmdW5jdGlvbiBwdXNoKGssdil7b3V0LnB1c2goW2ssU3RyaW5nKHY9PW51bGw/Jy0nOnYpXSk7fQogdHJ5e3B1c2goJ3NldFMnLHdpbmRvdy5feWtTZXRTfHwnLScpO31jYXRjaChfKXtwdXNoKCdzZXRTJywnLScpO30KIHRyeXt2YXIgcD0nLScscGU9ZG9jdW1lbnQuZ2V0RWxlbWVudEJ5SWQoJ3N2MScpOwogIGlmKHBlKXt2YXIgcj1wZS5nZXRCb3VuZGluZ0NsaWVudFJlY3QoKSxjcz1nZXRDb21wdXRlZFN0eWxlKHBlKTsKICAgcD1NYXRoLnJvdW5kKHIud2lkdGgpKyd4JytNYXRoLnJvdW5kKHIuaGVpZ2h0KSsnIGQ6Jytjcy5kaXNwbGF5KycgdjonK2NzLnZpc2liaWxpdHkrJyBvOicrY3Mub3BhY2l0eSsnIGJnOicrY3MuYmFja2dyb3VuZENvbG9yO30KICBwdXNoKCdzMXByb2JlJyxwKTt9Y2F0Y2goXyl7cHVzaCgnczFwcm9iZScsJy0nKTt9CiB0cnl7cHVzaCgneWstc3QnLChsb2NhbFN0b3JhZ2UuZ2V0SXRlbSgneWstc3QnKXx8Jy0nKS5zbGljZSgwLDIwMCkpO31jYXRjaChfKXtwdXNoKCd5ay1zdCcsJy0nKTt9CiB0cnl7cHVzaCgneWstbnN0Jyx3aW5kb3cuX195a05zdD9KU09OLnN0cmluZ2lmeSh3aW5kb3cuX195a05zdCgpKS5zbGljZSgwLDIwMCk6Jy0nKTt9Y2F0Y2goXyl7cHVzaCgneWstbnN0JywnLScpO30KIHRyeXtsb2NhbFN0b3JhZ2Uuc2V0SXRlbSgneWstbHN0JywnMScpO3B1c2goJ2xzJyxsb2NhbFN0b3JhZ2UuZ2V0SXRlbSgneWstbHN0Jyk9PT0nMSc/J29rJzonRkFJTCcpO31jYXRjaChlMil7cHVzaCgnbHMnLCdFUlInKTt9CiB0cnl7dmFyIGxpPWxpc3RJbmZvKCk7cHVzaCgnbGliJyxsaS5pZCsnIHJvd3MgJytsaS5sZW4rJyByb3cgJytsaS5yb3cpO31jYXRjaChfKXtwdXNoKCdsaWInLCctJyk7fQogdHJ5e3ZhciBkbT1bXTtbJ3N2MScsJ3N2MicsJ3N2MycsJ3N2NCddLmZvckVhY2goZnVuY3Rpb24oaWQpe3ZhciBlPWRvY3VtZW50LmdldEVsZW1lbnRCeUlkKGlkKTtkbS5wdXNoKGU/KGUudGV4dENvbnRlbnR8fCcnKS5zbGljZSgwLDE4KTonLScpO30pO3B1c2goJ2RvbScsJ1snK2RtLmpvaW4oJ3wnKSsnXScpO31jYXRjaChfKXtwdXNoKCdkb20nLCctJyk7fQogcmV0dXJuIG91dDsKfTsKd2luZG93Ll9feWtBcHBMb2c9ZnVuY3Rpb24oKXt0cnl7cmV0dXJuICh3aW5kb3cuWUsmJllLLmRiZ0dldCk/U3RyaW5nKFlLLmRiZ0dldCgpfHwnJyk6Jyc7fWNhdGNoKF8pe3JldHVybiAnJzt9fTsKfSkoKTsKPC9zY3JpcHQ+JycnCgpSRVBPUlRfQUREID0gcicnJyB2YXIgRlJDPSh3aW5kb3cuX195a0ZyYW1lcyYmd2luZG93Ll9feWtGcmFtZXMoKSl8fG51bGw7CiBMLnB1c2goJycpOwogTC5wdXNoKCdb2KPYqNi32KMg2KfZhNmB2LHZitmF2KfYql0nKTsKIGlmKEZSQyYmRlJDLmV2JiZGUkMuZXYubGVuZ3RoKXsKICBMLnB1c2goJ9is2YXYr9in2Ko6ICcrRlJDLm4rJyDCtyDYo9i32YjZhDogJytGUkMubWF4KycgbXMgwrcg2YHYsdmK2YXYp9iqINij2KjYt9ijINmF2YYgMzNtczogJysoRlJDLm4zM3x8MCkpOwogIHZhciBmZT1GUkMuZXYuc2xpY2UoKS5zb3J0KGZ1bmN0aW9uKGEsYil7cmV0dXJuIGIubXMtYS5tczt9KTsKICBmb3IodmFyIGZpPTA7Zmk8TWF0aC5taW4oMTQsZmUubGVuZ3RoKTtmaSsrKXt2YXIgZj1mZVtmaV07CiAgIEwucHVzaCgnLSAnK2YubXMrJ21zIMK3ICcrZi50KycgwrcgJytmLnNyYysnIMK3INi02KfYtNipOiAnKyhmLnNjcnx8Jy0nKSsnIMK3INi02YrYqjogJytmLnNoKycgwrcg2LPYrdioOiAnK2Yuc2MrJyDCtyAnK2YubGkrJyAoJytmLmxlbisnKSDCtyDYtdmBOiAnK2Yucm93KTt9CiB9IGVsc2UgTC5wdXNoKCctINmF2YHZiti0INis2YXYr9ipINmF2KrYs9is2YTYqScpOwogTC5wdXNoKCcnKTsKIEwucHVzaCgnW9it2KfZhNipINin2YTYqti32KjZitmCXScpOwogdHJ5e3ZhciBTUj13aW5kb3cuX195a1N0YXRlP3dpbmRvdy5fX3lrU3RhdGUoKTpbXTtmb3IodmFyIHNpPTA7c2k8U1IubGVuZ3RoO3NpKyspTC5wdXNoKFNSW3NpXVswXSsnOiAnK1NSW3NpXVsxXSk7fWNhdGNoKF8pe30KIEwucHVzaCgnJyk7CiBMLnB1c2goJ1vYs9is2YQg2KfZhNiq2LfYqNmK2YJdJyk7CiB0cnl7dmFyIGFsPXdpbmRvdy5fX3lrQXBwTG9nP3dpbmRvdy5fX3lrQXBwTG9nKCk6Jyc7CiAgaWYoYWwpe3ZhciBhbG49YWwuc3BsaXQoJ1xuJyk7aWYoYWxuLmxlbmd0aD4yMDApYWxuPWFsbi5zbGljZSgtMjAwKTtMLnB1c2goYWxuLmpvaW4oJ1xuJykpO31lbHNlIEwucHVzaCgnLSDZgdin2LbZiicpO31jYXRjaChfKXt9CicnJwoKRFJBV19BREQgPSByJycnIHZhciBGUkM9KHdpbmRvdy5fX3lrRnJhbWVzJiZ3aW5kb3cuX195a0ZyYW1lcygpKXx8bnVsbDsKIGJvZHkuYXBwZW5kQ2hpbGQoc2VjKCfYo9io2LfYoyDYp9mE2YHYsdmK2YXYp9iqJykpOwogaWYoRlJDJiZGUkMuZXYmJkZSQy5ldi5sZW5ndGgpewogIGJvZHkuYXBwZW5kQ2hpbGQobGVnZW5kKCfYp9mE2KzZhdiv2Kkgwrcg2KfZhNmI2YLYqiDCtyDYp9mE2YXYtdiv2LEgwrcg2KfZhNi02YrYqiDCtyDYs9it2Kggwrcg2KfZhNmC2KfYptmF2Kkgwrcg2KfZhNi12YEnKSk7CiAgdmFyIGZlPUZSQy5ldi5zbGljZSgpLnNvcnQoZnVuY3Rpb24oYSxiKXtyZXR1cm4gYi5tcy1hLm1zO30pOwogIGZvcih2YXIgZmk9MDtmaTxNYXRoLm1pbigxNCxmZS5sZW5ndGgpO2ZpKyspe3ZhciBmPWZlW2ZpXTsKICAgdmFyIHdyMj1lbCgnZGl2JywncGFkZGluZzo2cHggMDtib3JkZXItYm90dG9tOjFweCBzb2xpZCB2YXIoLS1saW5lLCMyNDFkM2EpJyk7CiAgIHdyMi5hcHBlbmRDaGlsZChlbCgnZGl2JywnZm9udC1zaXplOjE0cHg7Zm9udC13ZWlnaHQ6ODAwO2RpcmVjdGlvbjpsdHI7dW5pY29kZS1iaWRpOmlzb2xhdGU7dGV4dC1hbGlnbjpsZWZ0JyxmLm1zKycgbXMgwrcgJytmLnQrJyDCtyAnK2Yuc3JjKSk7CiAgIHdyMi5hcHBlbmRDaGlsZChlbCgnZGl2JywnZm9udC1zaXplOjEycHg7Y29sb3I6dmFyKC0tbXV0ZSwjYTk5ZmM0KTttYXJnaW4tdG9wOjJweCcsJ9i02KfYtNipICcrKGYuc2NyfHwnLScpKycgwrcg2LTZitiqICcrZi5zaCsnIMK3INiz2K3YqCAnK2Yuc2MrJyDCtyAnK2YubGkrJyAoJytmLmxlbisnKSDCtyDYtdmBICcrZi5yb3cpKTsKICAgYm9keS5hcHBlbmRDaGlsZCh3cjIpO30KICBib2R5LmFwcGVuZENoaWxkKGxlZ2VuZCgn2KXYrNmF2KfZhNmKINin2YTYrNmF2K/Yp9iqOiAnK0ZSQy5uKycgwrcg2KPYt9mI2YQ6ICcrRlJDLm1heCsnIG1zIMK3INij2KjYt9ijINmF2YYgMzNtczogJysoRlJDLm4zM3x8MCkpKTsKIH0gZWxzZSBib2R5LmFwcGVuZENoaWxkKHJvdygn2KfZhNit2KfZhNipJywn2YXZgdmK2LQg2KzZhdiv2Kkg2YXYqtiz2KzZhNipIOKAlCDYp9iz2K3YqCDYp9mE2YLYp9im2YXYqSDYqNiz2LHYudipINmF2LHYqSDZiNin2K3Yr9ipJywxKSk7CiBib2R5LmFwcGVuZENoaWxkKHNlYygn2K3Yp9mE2Kkg2KfZhNiq2LfYqNmK2YInKSk7CiB0cnl7dmFyIFNSPXdpbmRvdy5fX3lrU3RhdGU/d2luZG93Ll9feWtTdGF0ZSgpOltdOwogIGZvcih2YXIgc2k9MDtzaTxTUi5sZW5ndGg7c2krKylib2R5LmFwcGVuZENoaWxkKHJvdyhTUltzaV1bMF0sU1Jbc2ldWzFdLDEpKTt9Y2F0Y2goXyl7fQogYm9keS5hcHBlbmRDaGlsZChzZWMoJ9iz2KzZhCDYp9mE2KrYt9io2YrZgicpKTsKIHRyeXt2YXIgYWw9d2luZG93Ll9feWtBcHBMb2c/d2luZG93Ll9feWtBcHBMb2coKTonJzsKICBpZihhbCl7dmFyIGFsbj1hbC5zcGxpdCgnXG4nKTtpZihhbG4ubGVuZ3RoPjYwKWFsbj1hbG4uc2xpY2UoLTYwKTsKICAgYm9keS5hcHBlbmRDaGlsZChlbCgncCcsJ21hcmdpbjowO2ZvbnQtc2l6ZToxMXB4O2RpcmVjdGlvbjpsdHI7dW5pY29kZS1iaWRpOmlzb2xhdGU7d2hpdGUtc3BhY2U6cHJlLXdyYXA7d29yZC1icmVhazpicmVhay13b3JkO2NvbG9yOnZhcigtLW11dGUsI2E5OWZjNCknLGFsbi5qb2luKCdcbicpKSk7fQogIGVsc2UgYm9keS5hcHBlbmRDaGlsZChyb3coJy0nLCfZgdin2LbZiicsMSkpO31jYXRjaChfKXt9CicnJwoKZGVmIG9uY2Uob2xkLCBuZXcsIHRhZyk6CiAgICBnbG9iYWwgdAogICAgbiA9IHQuY291bnQob2xkKQogICAgaWYgbiAhPSAxOgogICAgICAgIHN5cy5leGl0KCdmcnJlYzogYW5jaG9yICVzIGZvdW5kICVkIHRpbWVzLCBleHBlY3RlZCAxJyAlICh0YWcsIG4pKQogICAgdCA9IHQucmVwbGFjZShvbGQsIG5ldywgMSkKCmlmICdpZD0ieWstZnJyZWMtanMiJyBub3QgaW4gdDoKICAgIGsgPSB0LnJmaW5kKCc8L2JvZHk+JykKICAgIGlmIGsgPCAwOgogICAgICAgIHN5cy5leGl0KCdmcnJlYzogbm8gPC9ib2R5PicpCiAgICB0ID0gdFs6a10gKyBSRUMgKyAnXG4nICsgdFtrOl0KCm9uY2UoIiBMLnB1c2goJ1VBOiAnK2QudWEpOyIsIFJFUE9SVF9BREQgKyAiIEwucHVzaCgnVUE6ICcrZC51YSk7IiwgJ3JlcG9ydC11YScpCm9uY2UoIiAgYm9keS5hcHBlbmRDaGlsZChzZWMoJ9in2YTZgFVzZXIgQWdlbnQnKSk7IiwgRFJBV19BREQgKyAiICBib2R5LmFwcGVuZENoaWxkKHNlYygn2KfZhNmAVXNlciBBZ2VudCcpKTsiLCAnZHJhdy11YScpCm9uY2UoJ21heC13aWR0aDo1NjBweDttYXgtaGVpZ2h0OjkydmgnLCAnbWF4LXdpZHRoOjcwMHB4O21heC1oZWlnaHQ6OTd2aCcsICdwYW5lbC1zaXplJykKb25jZSgncGFkZGluZzoxNHB4IDE0cHggMThweDtib3gtc2l6aW5nOmJvcmRlci1ib3g7Zm9udC1mYW1pbHk6aW5oZXJpdCcsCiAgICAgJ3BhZGRpbmc6MTZweCAxNnB4IDIwcHg7Ym94LXNpemluZzpib3JkZXItYm94O2ZvbnQtZmFtaWx5OmluaGVyaXQ7Zm9udC1zaXplOjE0cHgnLCAncGFuZWwtZm9udCcpCgppby5vcGVuKHAsICd3JywgZW5jb2Rpbmc9J3V0Zi04Jykud3JpdGUodCkKcHJpbnQoJ2ZycmVjIGFwcGxpZWQ6ICVkIGJ5dGVzOyByZWNvcmRlciArIGZyYW1lcy9zdGF0ZS9hcHBsb2cgc2VjdGlvbnM7IHBhbmVsIDcwMHB4Lzk3dmgvMTRweCcgJSBsZW4odC5lbmNvZGUoJ3V0Zi04JykpKQo=' | base64 -d > /tmp/frrec.py
test -s /tmp/frrec.py || { echo "frrec.py did not decode"; exit 1; }
python3 /tmp/frrec.py src/app/src/main/assets/www/index.html
W9=src/app/src/main/assets/www/index.html
grep -q 'id="yk-frrec-js"' $W9 || { echo "frrec: recorder missing"; exit 1; }
grep -q "__ykFrames" $W9 || { echo "frrec: frames api missing"; exit 1; }
grep -q "__ykState" $W9 || { echo "frrec: state api missing"; exit 1; }
grep -q "أبطأ الفريمات" $W9 || { echo "frrec: frames section missing"; exit 1; }
grep -q "سجل التطبيق" $W9 || { echo "frrec: app log section missing"; exit 1; }
grep -q "max-width:700px;max-height:97vh" $W9 || { echo "frrec: panel size not applied"; exit 1; }
echo "frrec applied: frame recorder + frames/state/app-log sections + 700px panel"
printf '%s' 'IyEvdXNyL2Jpbi9lbnYgcHl0aG9uMwoiIiJNYWtlIHRoZSB1cGRhdGUgbm90aWZpY2F0aW9uIGZvbGxvdyB0aGUgYXBwJ3Mgb3duIGxhbmd1YWdlLCBub3QgdGhlIHBob25lJ3MuCgpUaGUgcGFnZSBhbHJlYWR5IHN0b3JlcyB0aGUgY2hvc2VuIGxhbmd1YWdlIChsb2NhbFN0b3JhZ2UgJ3lrLWxhbmcnKS4gVGhpcyBhZGRzIGEKdGlueSBicmlkZ2UgbWV0aG9kIHRoYXQgY29waWVzIGl0IGludG8gU2hhcmVkUHJlZmVyZW5jZXMgKCJ5a19wcmVmcyIvImxhbmciKSwgYW5kCm1ha2VzIHRoZSB0d28gcGxhY2VzIHRoYXQgYnVpbGQgdGhlIG5vdGlmaWNhdGlvbiByZWFkIHRoYXQgdmFsdWUgZmlyc3QsIGZhbGxpbmcKYmFjayB0byB0aGUgcGhvbmUgbGFuZ3VhZ2UuIFB1cmVseSBhZGRpdGl2ZSwgaWRlbXBvdGVudC4iIiIKaW1wb3J0IGlvLCBvcywgc3lzCgpST09UID0gc3lzLmFyZ3ZbMV0gaWYgbGVuKHN5cy5hcmd2KSA+IDEgZWxzZSAnc3JjJwpKID0gb3MucGF0aC5qb2luKFJPT1QsICdhcHAvc3JjL21haW4vamF2YS9jb20vWW91U2FLaW5HL2FwcCcpClcgPSBvcy5wYXRoLmpvaW4oUk9PVCwgJ2FwcC9zcmMvbWFpbi9hc3NldHMvd3d3L2luZGV4Lmh0bWwnKQoKQlJJREdFX09MRCA9ICIiIiAgICBwdWJsaWMgY2xhc3MgQnJpZGdlIHsKICAgICAgICBASmF2YXNjcmlwdEludGVyZmFjZQogICAgICAgIHB1YmxpYyB2b2lkIHVwZGF0ZUNoZWNrKCkgeyIiIgpCUklER0VfTkVXID0gIiIiICAgIHB1YmxpYyBjbGFzcyBCcmlkZ2UgewogICAgICAgIC8qKiBUaGUgYXBwJ3Mgb3duIFVJIGxhbmd1YWdlLCBzbyB0aGUgdXBkYXRlIG5vdGlmaWNhdGlvbiBmb2xsb3dzIHRoZSBhcHAsIG5vdCB0aGUgcGhvbmUuICovCiAgICAgICAgQEphdmFzY3JpcHRJbnRlcmZhY2UKICAgICAgICBwdWJsaWMgdm9pZCBzZXRVaUxhbmcoU3RyaW5nIGxhbmcpIHsKICAgICAgICAgICAgdHJ5IHsKICAgICAgICAgICAgICAgIGdldFNoYXJlZFByZWZlcmVuY2VzKCJ5a19wcmVmcyIsIE1PREVfUFJJVkFURSkuZWRpdCgpCiAgICAgICAgICAgICAgICAgICAgICAgIC5wdXRTdHJpbmcoImxhbmciLCAiZW4iLmVxdWFscyhsYW5nKSA/ICJlbiIgOiAiYXIiKS5hcHBseSgpOwogICAgICAgICAgICB9IGNhdGNoIChUaHJvd2FibGUgaWdub3JlZCkgewogICAgICAgICAgICB9CiAgICAgICAgfQoKICAgICAgICBASmF2YXNjcmlwdEludGVyZmFjZQogICAgICAgIHB1YmxpYyB2b2lkIHVwZGF0ZUNoZWNrKCkgeyIiIgoKQVJfT0xEID0gJyAgICAgICAgYm9vbGVhbiBhciA9IExvY2FsZS5nZXREZWZhdWx0KCkuZ2V0TGFuZ3VhZ2UoKS5lcXVhbHMoImFyIik7JwpBUl9ORVcgPSAnJycgICAgICAgIFN0cmluZyB1aUxhbmcgPSBudWxsOwogICAgICAgIHRyeSB7CiAgICAgICAgICAgIHVpTGFuZyA9IGMuZ2V0U2hhcmVkUHJlZmVyZW5jZXMoInlrX3ByZWZzIiwgQ29udGV4dC5NT0RFX1BSSVZBVEUpLmdldFN0cmluZygibGFuZyIsIG51bGwpOwogICAgICAgIH0gY2F0Y2ggKFRocm93YWJsZSBpZ25vcmVkMikgewogICAgICAgIH0KICAgICAgICBib29sZWFuIGFyID0gdWlMYW5nICE9IG51bGwgPyAiYXIiLmVxdWFscyh1aUxhbmcpIDogTG9jYWxlLmdldERlZmF1bHQoKS5nZXRMYW5ndWFnZSgpLmVxdWFscygiYXIiKTsnJycKCkpTX09MRCA9ICJmdW5jdGlvbiBzZXRMYW5nKGwpe2xhbmc9bDtscygneWstbGFuZycsbCk7IgpKU19ORVcgPSAiZnVuY3Rpb24gc2V0TGFuZyhsKXtsYW5nPWw7bHMoJ3lrLWxhbmcnLGwpO3RyeXtpZih3aW5kb3cuWUsmJllLLnNldFVpTGFuZylZSy5zZXRVaUxhbmcobCl9Y2F0Y2goXyl7fTsiCgoKZGVmIHBhdGNoKHBhdGgsIG9sZCwgbmV3LCBtYXJrZXIsIGxhYmVsKToKICAgIGlmIG5vdCBvcy5wYXRoLmV4aXN0cyhwYXRoKToKICAgICAgICByYWlzZSBTeXN0ZW1FeGl0KCd1aWxhbmc6IG1pc3NpbmcgJyArIHBhdGgpCiAgICBzID0gaW8ub3BlbihwYXRoLCBlbmNvZGluZz0ndXRmLTgnKS5yZWFkKCkKICAgIGlmIG1hcmtlciBpbiBzOgogICAgICAgIHByaW50KCd1aWxhbmc6ICVzIGFscmVhZHkgYXBwbGllZCcgJSBsYWJlbCkKICAgICAgICByZXR1cm4KICAgIG4gPSBzLmNvdW50KG9sZCkKICAgIGlmIG4gIT0gMToKICAgICAgICByYWlzZSBTeXN0ZW1FeGl0KCd1aWxhbmc6ICVzIGFuY2hvciBmb3VuZCAlZCB0aW1lcywgZXhwZWN0ZWQgMScgJSAobGFiZWwsIG4pKQogICAgaW8ub3BlbihwYXRoLCAndycsIGVuY29kaW5nPSd1dGYtOCcsIG5ld2xpbmU9JycpLndyaXRlKHMucmVwbGFjZShvbGQsIG5ldywgMSkpCiAgICBwcmludCgndWlsYW5nOiAlcyBhcHBsaWVkJyAlIGxhYmVsKQoKCnBhdGNoKG9zLnBhdGguam9pbihKLCAnTWFpbkFjdGl2aXR5LmphdmEnKSwgQlJJREdFX09MRCwgQlJJREdFX05FVywgJ3NldFVpTGFuZycsICdicmlkZ2Ugc2V0VWlMYW5nJykKcGF0Y2gob3MucGF0aC5qb2luKEosICdVcGRhdGVSZWNlaXZlci5qYXZhJyksIEFSX09MRCwgQVJfTkVXLCAndWlMYW5nJywgJ1VwZGF0ZVJlY2VpdmVyIGxhbmd1YWdlJykKcGF0Y2gob3MucGF0aC5qb2luKEosICdZa0ZjbVNlcnZpY2UuamF2YScpLCBBUl9PTEQsIEFSX05FVywgJ3VpTGFuZycsICdZa0ZjbVNlcnZpY2UgbGFuZ3VhZ2UnKQpwYXRjaChXLCBKU19PTEQsIEpTX05FVywgJ1lLLnNldFVpTGFuZycsICdwYWdlIHNldExhbmcgYnJpZGdlIGNhbGwnKQoKcyA9IGlvLm9wZW4oVywgZW5jb2Rpbmc9J3V0Zi04JykucmVhZCgpCmZvciBtIGluICgnWUsuc2V0VWlMYW5nJywgJ3lrLWxhbmcnKToKICAgIGlmIG0gbm90IGluIHM6CiAgICAgICAgcmFpc2UgU3lzdGVtRXhpdCgndWlsYW5nIHZlcmlmeSBmYWlsZWQ6IG1pc3NpbmcgJyArIG0pCnByaW50KCd1aWxhbmc6IGRvbmUnKQo=' | base64 -d > /tmp/uilang.py
test -s /tmp/uilang.py || { echo "uilang.py did not decode"; exit 1; }
python3 /tmp/uilang.py src
grep -q "setUiLang" src/app/src/main/java/com/YouSaKinG/app/MainActivity.java || { echo "uilang: bridge missing"; exit 1; }
grep -q "yk_prefs" src/app/src/main/java/com/YouSaKinG/app/UpdateReceiver.java || { echo "uilang: receiver missing"; exit 1; }
grep -q "yk_prefs" src/app/src/main/java/com/YouSaKinG/app/YkFcmService.java || { echo "uilang: fcm service missing"; exit 1; }
grep -q "YK.setUiLang" src/app/src/main/assets/www/index.html || { echo "uilang: page call missing"; exit 1; }
echo "uilang applied: the update notification follows the app language"

)

# ---- Culprit recorder in the faults screen (TEST ONLY)
(
cat > /tmp/cu.js <<'CUEOF'
<script id="yk-culprit-js">(function(){
if(window.__ykCU)return; var CU=window.__ykCU={yk:'لأ'};
var B=[{},{},{}],bi=0,TOT={},ST={},WM=typeof WeakMap==='function'?new WeakMap():null,LO=null;
function acc(k,d){try{var b=B[bi];b[k]=(b[k]||0)+d;var o=TOT[k]||(TOT[k]={n:0,ms:0,max:0});o.n++;o.ms+=d;if(d>o.max)o.max=d;}catch(_){}}
function nm(k,f){var n='';try{n=f.name||'';if(!n){n=String(f).replace(/^\s*function\s*\([^)]*\)\s*\{/,'').replace(/^\s*\([^)]*\)\s*=>\s*\{?/,'').replace(/^\s*\/\*[\s\S]*?\*\/\s*/,'').replace(/^\s*\/\/[^\n]*\n?/,'').replace(/\s+/g,' ').replace(/^\s+/,'').slice(0,30);}}catch(_){}return k+' '+n;}
function wrap(k,f){if(typeof f!=='function'||f.__ykw)return f;var kk=nm(k,f);
 var w=function(){var t=performance.now();try{return f.apply(this,arguments);}finally{acc(kk,performance.now()-t);}};
 w.__ykw=1;try{if(WM)WM.set(f,w);}catch(_){}return w;}
var P=window.performance;
try{var SI=window.setInterval,ST0=window.setTimeout,RAF=window.requestAnimationFrame;
 window.setInterval=function(f,ms){var a=[].slice.call(arguments);if(typeof f==='function')a[0]=wrap('IV'+ms,f);return SI.apply(this,a);};
 window.setTimeout=function(f,ms){var a=[].slice.call(arguments);if(typeof f==='function')a[0]=wrap('TO',f);return ST0.apply(this,a);};
 window.requestAnimationFrame=function(f){return RAF.call(window,wrap('RAF',f));};
 var MO=window.MutationObserver;
 if(MO){window.MutationObserver=function(cb){return new MO(wrap('MO',cb));};window.MutationObserver.prototype=MO.prototype;}
 var AE=EventTarget.prototype.addEventListener,RE=EventTarget.prototype.removeEventListener;
 EventTarget.prototype.addEventListener=function(t,f,o){if((t==='scroll'||t==='touchmove')&&typeof f==='function')f=wrap('EV-'+t,f);return AE.call(this,t,f,o);};
 EventTarget.prototype.removeEventListener=function(t,f,o){try{if(WM&&WM.has(f))f=WM.get(f);}catch(_){}return RE.call(this,t,f,o);};
 // rotate the 3 buckets once per frame (this loop is registered first, so it runs first)
 (function rot(){bi=(bi+1)%3;B[bi]={};RAF.call(window,rot);})();
}catch(_){}
// native bridge: time every YK.* call through a Proxy (keeps all members working)
try{var y=window.YK;
 if(y&&typeof Proxy==='function'){var cache={};
  var px=new Proxy(y,{get:function(t,p){var v=t[p];if(typeof p!=='string'||typeof v!=='function')return v;
   if(!cache[p]){var kk='YK.'+p;cache[p]=function(){var s=performance.now();try{return v.apply(t,arguments);}finally{acc(kk,performance.now()-s);}};}
   return cache[p];}});
  try{window.YK=px;}catch(_){}
  CU.yk=(window.YK===px)?'مغلّف':'مش اتغلّف';}
 else CU.yk=y?'مش اتغلّف':'مفيش جسر';
}catch(_){CU.yk='خطأ';}
// long-animation-frame (newer WebView) names the script and function directly
try{if(window.PerformanceObserver&&PerformanceObserver.supportedEntryTypes&&PerformanceObserver.supportedEntryTypes.indexOf('long-animation-frame')>=0){
 new PerformanceObserver(function(l){try{l.getEntries().forEach(function(e){if(e.duration<50)return;
  var sc=(e.scripts||[]).slice().sort(function(a,b){return b.duration-a.duration;}).slice(0,2).map(function(s){
   var u=String(s.sourceURL||'').split('/').pop()||'index';return (s.sourceFunctionName||s.invoker||'?')+' '+u+':'+(s.sourceCharPosition||0)+' '+Math.round(s.duration)+'ms';});
  LO={at:Date.now(),txt:Math.round(e.duration)+'ms: '+sc.join(' | ')};});}catch(_){}}).observe({type:'long-animation-frame',buffered:false});
 CU.loaf='أيوه';}else CU.loaf='لأ';}catch(_){CU.loaf='لأ';}
CU.top=function(){try{var m={};for(var i=0;i<3;i++)for(var k in B[i])m[k]=(m[k]||0)+B[i][k];
 var a=Object.keys(m).map(function(k){return [k,Math.round(m[k])];}).filter(function(x){return x[1]>=2;}).sort(function(x,y){return y[1]-x[1];}).slice(0,3);
 var r={c:a};if(LO&&Date.now()-LO.at<2500)r.lo=LO.txt;return r;}catch(_){return null;}};
CU.tot=function(){try{return Object.keys(TOT).map(function(k){var o=TOT[k];return [k,o.n,Math.round(o.ms),Math.round(o.max)];}).sort(function(x,y){return y[2]-x[2];}).slice(0,6);}catch(_){return [];}};
})();</script>
CUEOF
cat > /tmp/cu_patch.py <<'PYEOF'
import io,sys
p=sys.argv[1]
h=io.open(p,encoding='utf-8',newline='').read()
cu=io.open('/tmp/cu.js',encoding='utf-8').read().rstrip('\n')
# 1) wrapper first thing in <head>
H="<head>\n"
assert h.count(H)==1,'head marker'
h=h.replace(H,H+cu+"\n",1)
# 2) frame recorder stores who was busy
A="FR.ev.push({t:hhmmss(),ms:Math.round(ms),src:src,"
assert h.count(A)==1,'frrec push'
h=h.replace(A,"FR.ev.push({cu:(window.__ykCU?window.__ykCU.top():null),t:hhmmss(),ms:Math.round(ms),src:src,",1)
# 3) screen: one extra line per slow frame, plus a totals table
B1="   wr2.appendChild(el('div','font-size:12px;color:var(--mute,#a99fc4);margin-top:2px','شاشة '+(f.scr||'-')+' · شيت '+f.sh+' · سحب '+f.sc+' · '+f.li+' ('+f.len+') · صف '+f.row));\n"
assert h.count(B1)==1,'screen row'
B2=B1+"   if(f.cu&&((f.cu.c&&f.cu.c.length)||f.cu.lo))wr2.appendChild(el('div','font-size:12px;color:var(--gb,#7ee0f2);margin-top:2px;direction:ltr;unicode-bidi:isolate;text-align:left','سبب الجمدة: '+(f.cu.c||[]).map(function(x){return x[0]+' '+x[1]+'ms'}).join(' | ')+(f.cu.lo?' | LoAF '+f.cu.lo:'')));\n"
h=h.replace(B1,B2,1)
C1="  body.appendChild(legend('إجمالي الجمدات: '+FRC.n+' · أطول: '+FRC.max+' ms · أبطأ من 33ms: '+(FRC.n33||0)));\n"
assert h.count(C1)==1,'screen legend'
C2=C1+"  try{var CT=window.__ykCU?window.__ykCU.tot():[];if(CT.length){body.appendChild(sec('أكتر الدوال أخذاً للوقت (الجلسة)'));body.appendChild(legend('الدالة · عدد المرات · إجمالي ms · أطول ms · الجسر: '+window.__ykCU.yk+' · LoAF: '+window.__ykCU.loaf));for(var ci=0;ci<CT.length;ci++)body.appendChild(el('div','font-size:12px;direction:ltr;unicode-bidi:isolate;text-align:left;padding:3px 0',CT[ci][0]+' · '+CT[ci][1]+'x · '+CT[ci][2]+'ms · max '+CT[ci][3]+'ms'));}}catch(_){}\n"
h=h.replace(C1,C2,1)
# 4) the shared text report
D1="   L.push('- '+f.ms+'ms · '+f.t+' · '+f.src+' · شاشة: '+(f.scr||'-')+' · شيت: '+f.sh+' · سحب: '+f.sc+' · '+f.li+' ('+f.len+') · صف: '+f.row);}\n"
assert h.count(D1)==1,'text row'
D2="   L.push('- '+f.ms+'ms · '+f.t+' · '+f.src+' · شاشة: '+(f.scr||'-')+' · شيت: '+f.sh+' · سحب: '+f.sc+' · '+f.li+' ('+f.len+') · صف: '+f.row);\n   if(f.cu&&((f.cu.c&&f.cu.c.length)||f.cu.lo))L.push('    سبب الجمدة: '+(f.cu.c||[]).map(function(x){return x[0]+' '+x[1]+'ms'}).join(' | ')+(f.cu.lo?' | LoAF '+f.cu.lo:''));}\n   try{if(window.__ykCU){var CT2=window.__ykCU.tot();L.push('أكتر الدوال أخذاً للوقت (جسر: '+window.__ykCU.yk+' · LoAF: '+window.__ykCU.loaf+')');for(var cj=0;cj<CT2.length;cj++)L.push('  '+CT2[cj][0]+' · '+CT2[cj][1]+'x · '+CT2[cj][2]+'ms · max '+CT2[cj][3]+'ms');}}catch(_){}\n"
h=h.replace(D1,D2,1)
io.open(p,'w',encoding='utf-8',newline='').write(h)
print('culprit recorder patched',len(h))
PYEOF
test -s /tmp/cu.js || { echo 'cu.js did not write'; exit 1; }
python3 /tmp/cu_patch.py src/app/src/main/assets/www/index.html
W=src/app/src/main/assets/www/index.html
grep -q 'id="yk-culprit-js"' $W || { echo "cu: recorder missing"; exit 1; }
grep -q 'سبب الجمدة' $W || { echo "cu: reason line missing"; exit 1; }
grep -q 'أكتر الدوال' $W || { echo "cu: totals table missing"; exit 1; }
grep -q '__ykCU.top()' $W || { echo "cu: frame hook missing"; exit 1; }
python3 - "$W" <<'PYV'
import io,sys
h=io.open(sys.argv[1],encoding='utf-8').read()
i=h.index('id="yk-culprit-js"'); j=h.index('id="yk-faults-js0"')
if not i<j: raise SystemExit('cu: recorder must load before the faults script')
if h.count('id="yk-culprit-js"')!=1: raise SystemExit('cu: recorder duplicated')
print('cu: recorder first in head, faults script after it')
PYV
echo "cu applied: culprit recorder + reason line + session totals"

)

# ---- Library scroll freeze (scroll gate, heart budget, fit/upd, playback sync)
(
cat > /tmp/fix4.py <<'PYEOF'
import io, sys

p = sys.argv[1]
h = io.open(p, encoding='utf-8', newline='').read()


def once(old, new, tag):
    global h
    n = h.count(old)
    if n != 1:
        raise SystemExit('anchor %s found %d times' % (tag, n))
    h = h.replace(old, new, 1)


GATE = '''<script id="yk-scrollgate-js">(function(){
if(window.__ykScrolling!==undefined)return;
window.__ykScrolling=0;
function on(){window.__ykScrolling=1;clearTimeout(window.__ykST);window.__ykST=setTimeout(function(){window.__ykScrolling=0},220)}
try{document.addEventListener('scroll',on,true)}catch(_){}
try{document.addEventListener('touchmove',on,{capture:true,passive:true})}catch(_){}
try{addEventListener('wheel',on,{capture:true,passive:true})}catch(_){}
})();</script>
'''
once('<script id="yk-faults-js0">', GATE + '<script id="yk-faults-js0">', 'gate')

old_mo = """ function mark(n){if(!n||!n.isConnected)return;if(n.nodeType===1&&n.classList.contains('yk-hv'))return;try{scan(n)}catch(e){}}
 function run(){mark(document.body)}
 window.YKHeartAll=function(){try{run()}catch(e){}};
 function start(){
  try{new MutationObserver(function(ms){
   /* runs as a microtask, before the next paint: the old glyph is never drawn */
   var seen=new Set();
   for(var i=0;i<ms.length;i++){var m=ms[i];
    if(m.type==='characterData'){if(!seen.has(m.target)){seen.add(m.target);mark(m.target)}}
    else for(var j=0;j<m.addedNodes.length;j++){var n=m.addedNodes[j];if((n.nodeType===1||n.nodeType===3)&&!seen.has(n)){seen.add(n);mark(n)}}}
  }).observe(document.body,{childList:true,subtree:true,characterData:true})}catch(e){}
  run()}"""

new_mo = """ function mark(n){if(!n||!n.isConnected)return;if(n.nodeType===1&&n.classList.contains('yk-hv'))return;try{scan(n)}catch(e){}}
 function run(){mark(document.body)}
 window.YKHeartAll=function(){try{run()}catch(e){}};
 var dirty=new Set(),dt=null;
 function flush(){dt=null;var a=Array.from(dirty);dirty.clear();for(var i=0;i<a.length;i++){try{scan(a[i])}catch(e){}}}
 function defer(n){dirty.add(n);if(!dt)dt=setTimeout(flush,60)}
 function start(){
  try{new MutationObserver(function(ms){
   /* idle: fix the node now, before the next paint, so a tapped heart never shows the old glyph.
      scrolling: batch it, because the list re-renders rows every frame and a full scan there is the freeze. */
   var now=!window.__ykScrolling,budget=8;
   var seen=new Set();
   for(var i=0;i<ms.length;i++){var m=ms[i];
    if(m.type==='characterData'){var tg=m.target;if(!seen.has(tg)){seen.add(tg);if(now&&budget-->0)mark(tg);else defer(tg)}}
    else for(var j=0;j<m.addedNodes.length;j++){var n=m.addedNodes[j];if((n.nodeType===1||n.nodeType===3)&&!seen.has(n)){seen.add(n);if(now&&budget-->0)mark(n);else defer(n)}}}
  }).observe(document.body,{childList:true,subtree:true,characterData:true})}catch(e){}
  run()}"""
once(old_mo, new_mo, 'heart-mo')

once("""  if(touched)par.replaceChild(frag,n);""",
     """  if(touched){TCH=1;par.replaceChild(frag,n)}""", 'fixText-touched')

once("""  solo(el);if(el.parentNode&&el.parentNode.nodeType===1&&el.parentNode!==document.body)solo(el.parentNode);""",
     """            if(!TCH)return;TCH=0;
            solo(el);if(el.parentNode&&el.parentNode.nodeType===1&&el.parentNode!==document.body)solo(el.parentNode);""", 'scan-solo')

once(""" function fixText(n){""", """           var TCH=0;
           function fixText(n){""", 'tch-decl')

once("""function fit(){var qh=document.getElementById("qh");""",
     """function fit(){if(window.__ykScrolling)return;var qh=document.getElementById("qh");""", 'qh-fit')

once("""try{new MutationObserver(fit).observe(document.body,{subtree:true,childList:true,characterData:true})}catch(e){}""",
     """try{new MutationObserver(function(){if(window.__ykScrolling||window.__ykFitQ)return;window.__ykFitQ=1;requestAnimationFrame(function(){window.__ykFitQ=0;if(!window.__ykScrolling)try{fit()}catch(e){}})}).observe(document.body,{subtree:true,childList:true,characterData:true})}catch(e){}""", 'qh-fit-mo')

once("""function upd(){var h=document.getElementById("yk-lhandle");""",
     """function upd(){if(window.__ykScrolling)return;var h=document.getElementById("yk-lhandle");""", 'upd')

once("""try{new MutationObserver(upd).observe(document.body,{subtree:true,childList:true,characterData:true})}catch(e){}""",
     """try{new MutationObserver(function(){if(window.__ykScrolling||window.__ykUpdQ)return;window.__ykUpdQ=1;requestAnimationFrame(function(){window.__ykUpdQ=0;if(!window.__ykScrolling)try{upd()}catch(e){}})}).observe(document.body,{subtree:true,childList:true,characterData:true})}catch(e){}""", 'upd-mo')

io.open(p, 'w', encoding='utf-8', newline='').write(h)
print('fix4 applied', len(h.encode()))
PYEOF
python3 /tmp/fix4.py src/app/src/main/assets/www/index.html
python3 - <<'PY2'
import io
p='src/app/src/main/assets/www/playback-rows.js'
s=io.open(p,encoding='utf-8').read()
old='function sync(){\n  const s=read();'
if s.count(old)!=1: raise SystemExit('playback sync anchor %d' % s.count(old))
if '__ykScrolling' not in s:
    s=s.replace(old,'function sync(){\n  if(window.__ykScrolling)return;\n  const s=read();',1)
    io.open(p,'w',encoding='utf-8').write(s)
print('playback-rows sync gated on scroll')
PY2
W=src/app/src/main/assets/www/index.html
grep -q 'id="yk-scrollgate-js"' $W || { echo 'freeze: scroll gate missing'; exit 1; }
grep -q 'budget=8' $W || { echo 'freeze: heart budget missing'; exit 1; }
grep -q 'if(window.__ykScrolling)return;var qh' $W || { echo 'freeze: fit gate missing'; exit 1; }
grep -q 'if(window.__ykScrolling)return;var h=document.getElementById("yk-lhandle")' $W || { echo 'freeze: upd gate missing'; exit 1; }
grep -q 'window.__ykFitQ' $W || { echo 'freeze: fit coalescing missing'; exit 1; }
grep -q 'window.__ykUpdQ' $W || { echo 'freeze: upd coalescing missing'; exit 1; }
grep -q '__ykScrolling' src/app/src/main/assets/www/playback-rows.js || { echo 'freeze: playback sync gate missing'; exit 1; }
python3 - "$W" <<'PYV'
import io,sys
h=io.open(sys.argv[1],encoding='utf-8').read()
if not h.index('id="yk-scrollgate-js"')<h.index('id="yk-faults-js0"'): raise SystemExit('freeze: gate must load before the faults script')
if h.count('id="yk-scrollgate-js"')!=1: raise SystemExit('freeze: gate duplicated')
print('freeze: gate first, heart budget 8, fit/upd gated and coalesced')
PYV
echo "freeze fixes applied"

)

# ---- b581 row-only heart, lighter library open, fewer idle passes
(
cat > /tmp/fix5.py <<'PYEOF'
import io, sys

p = sys.argv[1]
h = io.open(p, encoding='utf-8', newline='').read()

def once(old, new, tag):
    global h
    n = h.count(old)
    if n != 1:
        raise SystemExit('anchor %s found %d times' % (tag, n))
    h = h.replace(old, new, 1)

# 1) heart tap: flip only the rows that show this song (was a full library re-render, ~450ms per tap)
once("function favT(s){if(s.online)return;const x=S(s);x.f=x.f?0:1;sv();favUI();renderLib()}",
     "function favT(s){if(s.online)return;const x=S(s);x.f=x.f?0:1;sv();favUI();\n"
     " if(lv==='fav'){renderLib();return}\n"
     " var on=!!x.f,hit=0,lis=document.querySelectorAll('#list li');\n"
     " for(var i=0;i<lis.length;i++){var li=lis[i];if(li.__ykS!==s)continue;\n"
     "  var hb=li.querySelector('button.ykib-h');\n"
     "  if(hb){hb.textContent=on?'\\u2665':'\\u2661';hb.classList.toggle('on',on);hb.style.setProperty('color',on?'var(--gb)':'var(--ink)','important');hit++}}\n"
     " if(!hit)renderLib()}", 'favT')

# 2) rows remember their song, so the heart can find its own row
once("const li=document.createElement('li');if(q[qi]===s)li.className='cur';",
     "const li=document.createElement('li');li.__ykS=s;if(q[qi]===s)li.className='cur';", 'rowid')

# 3) library open: the language walk only matters for English
once("function renderLib(){window.__ykBulk=1;try{return __ykRL0.apply(this,arguments)}finally{window.__ykBulk=0;try{walk(document.getElementById('list'))}catch(_){}}}",
     "function renderLib(){window.__ykBulk=1;try{return __ykRL0.apply(this,arguments)}finally{window.__ykBulk=0;if(document.documentElement.lang==='en'){try{walk(document.getElementById('list'))}catch(_){}}}}", 'walk')

# 4) queue-number fit: only when the number or the width actually changed
once('function fit(){if(window.__ykScrolling)return;var qh=document.getElementById("qh");if(!qh)return;',
     'function fit(force){if(window.__ykScrolling)return;var qh=document.getElementById("qh");if(!qh)return;\n'
     '  var sig=(qh.textContent||"")+"|"+qh.clientWidth;if(!force||force.type){}else{force=0}\n'
     '  if(!force&&sig===window.__ykFitSig)return;window.__ykFitSig=sig;', 'qfit')

# 5) library handle title/empty state: same idea, only when something changed
once('function upd(){if(window.__ykScrolling)return;var h=document.getElementById("yk-lhandle");if(!h)return;',
     'function upd(force){if(window.__ykScrolling)return;var h=document.getElementById("yk-lhandle");if(!h)return;\n'
     ' var _l=document.getElementById("list"),_b=document.querySelector("#sub button.on");\n'
     ' var sig=(_l?_l.children.length:-1)+"|"+(_b?_b.getAttribute("data-v"):"")+"|"+document.documentElement.lang;\n'
     ' if(force&&force.type)force=0;\n'
     ' if(!force&&sig===window.__ykUpdSig)return;window.__ykUpdSig=sig;', 'lupd')

# 6) the radio/pads refresh ran on every mutation and every 800ms
once("function run(){mark();pads();radio()}",
     "function run(){if(document.hidden)return;mark();pads();radio()}", 'run')
once("var t=null;function later(){clearTimeout(t);t=setTimeout(run,120)}",
     "var t=null;function later(){clearTimeout(t);t=setTimeout(run,300)}", 'later')
once("setInterval(run,800);", "setInterval(run,1600);", 'runiv')


# 7) a big deferred heart pass runs in small chunks instead of one 250-600ms task
once(" function flush(){dt=null;var a=Array.from(dirty);dirty.clear();for(var i=0;i<a.length;i++){try{scan(a[i])}catch(e){}}}",
     " function flush(){dt=null;var a=Array.from(dirty);dirty.clear();var B=12;\n"
     "  for(var i=0;i<a.length;i++){try{scan(a[i])}catch(e){}\n"
     "   if(i===B-1&&a.length>B){for(var j=i+1;j<a.length;j++)dirty.add(a[j]);dt=setTimeout(flush,0);break}}}", 'chunkflush')

io.open(p, 'w', encoding='utf-8').write(h)
print('fix5 applied to', p, len(h.encode()))
PYEOF
python3 /tmp/fix5.py src/app/src/main/assets/www/index.html
python3 - src/app/src/main/assets/www/playback-rows.js <<'PY2'
import io,sys
p=sys.argv[1]
s=io.open(p,encoding='utf-8',newline='').read()
old='setInterval(sync,300);sync();'
if s.count(old)!=1: raise SystemExit('playback interval anchor %d'%s.count(old))
s=s.replace(old,'setInterval(sync,900);sync();',1)
io.open(p,'w',encoding='utf-8').write(s)
print('playback sync 300 -> 900')
PY2
W=src/app/src/main/assets/www/index.html
grep -q 'li.__ykS=s;' $W || { echo 'b581: row id missing'; exit 1; }
grep -q 'if(lv===.fav.){renderLib();return}' $W || { echo 'b581: favT guard missing'; exit 1; }
grep -q "document.documentElement.lang==='en'" $W || { echo 'b581: walk gate missing'; exit 1; }
grep -q 'window.__ykFitSig' $W || { echo 'b581: fit signature missing'; exit 1; }
grep -q 'window.__ykUpdSig' $W || { echo 'b581: upd signature missing'; exit 1; }
grep -q 'setInterval(run,1600)' $W || { echo 'b581: run interval missing'; exit 1; }
grep -q 'var B=12;' $W || { echo 'b581: chunked flush missing'; exit 1; }
grep -q 'setInterval(sync,900)' src/app/src/main/assets/www/playback-rows.js || { echo 'b581: playback 900 missing'; exit 1; }
python3 - "$W" <<'PYV'
import io,sys
h=io.open(sys.argv[1],encoding='utf-8').read()
if h.count('function favT(s)')!=1: raise SystemExit('b581: favT duplicated')
i=h.index('function favT(s)');
if 'renderLib()' in h[i:i+700] and h.index('if(lv===\'fav\')',i)>i+700: raise SystemExit('b581: favT still re-renders')
print('b581 fixes present')
PYV
echo 'b581 applied'

)

# ---- b587 bridge cache and watchdog, lighter idle passes, dlog without commit
(
python3 .github/fix6.py .
W=src/app/src/main/assets/www/index.html
M=src/app/src/main/java/com/YouSaKinG/app/MainActivity.java
grep -q 'id="yk-bridge-js"' $W || { echo 'b587: bridge script missing'; exit 1; }
grep -q '__ykBridgeStats' $W || { echo 'b587: watchdog missing'; exit 1; }
grep -q 'window.__ykRSget' src/app/src/main/assets/www/playback-rows.js || { echo 'b587: playback still calls the bridge'; exit 1; }
grep -q 'sb.toString()).apply();' $M || { echo 'b587: dlog still commits'; exit 1; }
echo 'b587 applied'

)

# ---- TEST ONLY - WebView debugging (must not exist in an official build)
(
M=src/app/src/main/java/com/YouSaKinG/app/MainActivity.java
python3 - "$M" <<'PYW'
import io, sys
p = sys.argv[1]
s = io.open(p, encoding='utf-8').read()
if 'setWebContentsDebuggingEnabled' not in s:
    a = '    protected void onCreate(Bundle savedInstanceState) {'
    if s.count(a) != 1: raise SystemExit('onCreate anchor %d' % s.count(a))
    s = s.replace(a, a + '\n        WebView.setWebContentsDebuggingEnabled(true); // TEST BUILDS ONLY', 1)
    io.open(p, 'w', encoding='utf-8', newline='').write(s)
print('webview debugging: on' if 'setWebContentsDebuggingEnabled(true)' in s else 'webview debugging: FAILED')
PYW
grep -q 'setWebContentsDebuggingEnabled(true)' "$M" || { echo "webview debugging not enabled"; exit 1; }
echo "TEST-ONLY webview debugging enabled (never in an official build)"

)

# ---- Scroll-path fixes (narrow observers, no scroll-path writes)
(
python3 - <<'PYSCROLL'
import io
W='src/app/src/main/assets/www/'
def patch(fn,pairs):
    p=W+fn; s=io.open(p,encoding='utf-8').read(); log=[]
    for name,a,b in pairs:
        c=s.count(a)
        if c==0: log.append(name+':SKIP'); continue
        if c!=1: raise SystemExit('%s anchor count %d' % (name,c))
        s=s.replace(a,b); log.append(name+':OK')
    io.open(p,'w',encoding='utf-8',newline='').write(s)
    return log
log=[]
log+=patch('index.html',[
  ("row-longpress-scroll", "n.addEventListener('pointerdown',function(e){if(e&&e.pointerType==='mouse'&&e.button!==0)return;ykT=setTimeout(function(){ykT=null;n.__ykLp=1;try{if(navigator.vibrate)navigator.vibrate(12)}catch(_){}ykRowMenuOpen();},480)});",
   "n.addEventListener('pointerdown',function(e){if(e&&e.pointerType==='mouse'&&e.button!==0)return;n.__ykY=e.clientY;n.__ykX=e.clientX;ykT=setTimeout(function(){ykT=null;if(window.__ykScrolling)return;n.__ykLp=1;try{if(navigator.vibrate)navigator.vibrate(12)}catch(_){}ykRowMenuOpen();},480);if(!n.__ykPM){n.__ykPM=function(ev){if(!ykT)return;if(Math.abs(ev.clientY-n.__ykY)>10||Math.abs(ev.clientX-n.__ykX)>10){clearTimeout(ykT);ykT=null}};n.addEventListener('pointermove',n.__ykPM,{passive:true})}});"),
  ("icons-head", "<head>",
   "<head>\n<script id=\"yk-hicons\">/* the drawn heart is the source: no glyph is ever written or rewritten */\nvar HV='<span class=\"yk-hv\"></span>',HV_O='<span class=\"yk-hv o\"></span>',YKH_SVG='<svg class=\"ykhrt\" viewBox=\"0 0 24 24\" width=\"14\" height=\"14\" aria-hidden=\"true\" style=\"width:14px;height:14px;vertical-align:-2px;fill:currentColor;flex:none;display:inline-block\"><path d=\"M12 21s-7-4.6-9.2-9C1.2 8.5 3 5 6.5 5c2 0 3.4 1.1 4.2 2.2l1.3 1.7 1.3-1.7C14.1 6.1 15.5 5 17.5 5 21 5 22.8 8.5 21.2 12 19 16.4 12 21 12 21z\"/></svg>';\nvar YKHX=function(t){return String(t==null?'':t).split('{h}').join(YKH_SVG)};\n</script>"),
  ('heart-narrow', "function mark(){var els=document.querySelectorAll('.fav-heart,button');",
   "function mark(){var els=document.querySelectorAll('#r-stations .fav-heart,#r-stations button');"),
  ('heart-gate', "function run(){if(document.hidden)return;mark();pads();radio()}",
   "function run(){if(document.hidden||window.__ykScrolling)return;mark();pads();radio()}"),
  ('qcap-raf', "window.addEventListener('scroll',f,{passive:true});window.addEventListener('resize',f);",
   "var __ykq=0;window.addEventListener('scroll',function(){if(__ykq)return;__ykq=requestAnimationFrame(function(){__ykq=0;f()})},{passive:true});window.addEventListener('resize',f);"),
  ('pcfix-nowrite', "window.addEventListener('scroll',z,{passive:true});if(tp)new MutationObserver(z).observe(tp,{attributes:true,attributeFilter:['hidden']});z()",
   "if(tp)new MutationObserver(z).observe(tp,{attributes:true,attributeFilter:['hidden']});z()"),
  ('sweep-gate', "function sweep(){\n  glow();",
   "function sweep(){\n  if(window.__ykScrolling){clearTimeout(t);t=setTimeout(sweep,300);return}\n  glow();"),
  ('lhpin-gate', "setInterval(gap,700)", "setInterval(function(){if(window.__ykScrolling)return;gap()},700)"),
  ('qline-gate', "setInterval(fix,500)", "setInterval(function(){if(window.__ykScrolling)return;fix()},500)"),
  ('libsheet-gate', "setInterval(function(){if(!window.__lfT){window.__lfT=1;}lf()},300)",
   "setInterval(function(){if(window.__ykScrolling)return;if(!window.__lfT){window.__lfT=1;}lf()},300)"),
  ('cap-gate', "function f(){var s=document.getElementById('yk-stk'),b=document.querySelector('#q-library-pane .q-library');if(!s)return;var sb=s.getBoundingClientRect().bottom;",
   "function f(force){var s=document.getElementById('yk-stk'),b=document.querySelector('#q-library-pane .q-library');if(!s)return;var __sg=(window.scrollY||document.documentElement.scrollTop||0)+'|'+innerHeight+'|'+innerWidth+'|'+(b?1:0)+'|'+(b&&b.closest('[hidden]')?1:0)+'|'+(document.getElementById('q-library-pane')?1:0);if(!force&&__sg===window.__ykCapSig)return;window.__ykCapSig=__sg;var sb=s.getBoundingClientRect().bottom;"),
  ('cap-click', "document.addEventListener('click',function(){setTimeout(f,50)},true);setInterval(f,300)",
   "document.addEventListener('click',function(){setTimeout(function(){f(1)},50)},true);setInterval(f,300)"),
  ('cap-lp', "if(!lp.hidden&&(window.scrollY||document.documentElement.scrollTop)>0)window.scrollTo(0,0);f()})",
   "if(!lp.hidden&&(window.scrollY||document.documentElement.scrollTop)>0)window.scrollTo(0,0);f(1)})"),
  ("favb-static", "<button id=\"favb\">♡ مفضلة</button>",
   "<button id=\"favb\"><span class=\"yk-hv o\"></span> مفضلة</button>"),
  ("favui", "$('favb').textContent=(f?'♥':'♡')+' مفضلة';",
   "$('favb').innerHTML=(f?HV:HV_O)+' مفضلة';"),
  ("librow-heart", "const hb=btn(isF(s)?'♥':'♡',function(e){if(e&&e.stopPropagation)e.stopPropagation();pldClose();favT(s)});hb.setAttribute('aria-label','مفضلة');hb.className='ykib ykib-h';",
   "const hb=btn('',function(e){if(e&&e.stopPropagation)e.stopPropagation();pldClose();favT(s)});hb.setAttribute('aria-label','مفضلة');hb.className='ykib ykib-h';hb.innerHTML=isF(s)?HV:HV_O;"),
  ("favupd", "if(hb){hb.textContent=on?'\\u2665':'\\u2661';",
   "if(hb){hb.innerHTML=on?HV:HV_O;"),
  ("menu-label", "[isF(s)?'♥ إزالة من المفضلة':'♡ إضافة للمفضلة',",
   "[isF(s)?HV+' إزالة من المفضلة':HV_O+' إضافة للمفضلة',"),
  ("menu-inner", "items.forEach(it=>{const x=mkEl('button','mi',it[0]);",
   "items.forEach(it=>{const x=mkEl('button','mi');x.innerHTML=it[0];"),
  ("en-regex", "[/^([♡♥]) مفضلة$/,m=>m[1]+' Favorite'],",
   "[/^مفضلة$/,m=>'Favorite'],"),
  ("en-dict", "\"♥ إزالة من المفضلة\":\"♥ Remove from favorites\",\"♡ إضافة للمفضلة\":\"♡ Add to favorites\",",
   ""),
  ("station-heart", "h.textContent=on?'♥':'♡';h.classList.toggle('on',on);",
   "h.textContent='';h.classList.toggle('on',on);"),
  ("fav-title", "$('fav-title').textContent='♥ '+T('محطاتي المفضلة','My favourite stations');",
   "$('fav-title').innerHTML=HV+' '+T('محطاتي المفضلة','My favourite stations');"),
  ("hint-fav", "p.textContent=T('اضغط ♡ جنب أي محطة عشان تظهر هنا','Tap ♡ next to any station to show it here');",
   "p.innerHTML=YKHX(T('اضغط {h} جنب أي محطة عشان تظهر هنا','Tap {h} next to any station to show it here'));"),
  ("hint-ab", "p.textContent=mode==='last'?T('لسه ما شغّلتش أي محطة','No station played yet'):T('اضغط ♡ جنب أي محطة عشان تظهر هنا','Tap \\u2661 next to any station to show it here');",
   "p.innerHTML=mode==='last'?T('لسه ما شغّلتش أي محطة','No station played yet'):YKHX(T('اضغط {h} جنب أي محطة عشان تظهر هنا','Tap {h} next to any station to show it here'));"),
  ("hint-rec", "p.textContent=T('لسه ما ضفتش مقرئين. دوّر على مقرئ واضغط ♡ جنب اسمه','No favourites yet. Search a reciter and tap \\u2661 next to the name');",
   "p.innerHTML=YKHX(T('لسه ما ضفتش مقرئين. دوّر على مقرئ واضغط {h} جنب اسمه','No favourites yet. Search a reciter and tap {h} next to the name'));"),
  ("abh", "nb.className='abh';nb.textContent='\\u2665';",
   "nb.className='abh';nb.innerHTML=HV;"),
  ("abfav-btn", "if(b){b.textContent='\\u2665 '+T('المفضلة','Favourites');",
   "if(b){b.innerHTML=HV+' '+T('المفضلة','Favourites');"),
  ("ab-title", "$('yk-abt').textContent=mode==='last'?'\\u21BA '+T('آخر ٥ محطات','Last 5 stations'):'\\u2665 '+T('المفضلة','Favourites')}",
   "$('yk-abt').innerHTML=mode==='last'?'\\u21BA '+T('آخر ٥ محطات','Last 5 stations'):HV+' '+T('المفضلة','Favourites')}"),
  ("heart-read-1", "var isH=e.classList.contains('fav-heart'),t=(e.textContent||'').trim();\n   if(!isH&&t!=='♥'&&t!=='♡')continue;",
   "var isH=e.classList.contains('fav-heart');\n   if(!isH)continue;"),
  ("heart-read-2", "var on=isH?(e.classList.contains('on')||e.getAttribute('aria-pressed')==='true'):(t==='♥');",
   "var on=(e.classList.contains('on')||e.getAttribute('aria-pressed')==='true');"),
  ("favui-dataf", "$('favb').innerHTML=(f?HV:HV_O)+' مفضلة';$('favb').classList.toggle('on',f)",
   "$('favb').innerHTML=(f?HV:HV_O)+' مفضلة';$('favb').dataset.f=f?'1':'0';$('favb').classList.toggle('on',f)"),
  ("drop-heartall", "<script>/* yk-heartall: the approved heart (same path as the station rows) everywhere a heart is drawn */\n(function(){\n var FI=String.fromCharCode(9829), OU=String.fromCharCode(9825);\n function skip(el){if(!el||!el.closest)return true;if(el.closest('.yk-hrt,.yk-fh'))return true;if(el.closest('.fav-heart'))return true;\n  try{var cs=getComputedStyle(el);if(parseFloat(cs.fontSize)===0)return true}catch(e){}\n  return false}\n           var TCH=0;\n           function fixText(n){\n  var par=n.parentNode;if(!par||par.nodeType!==1)return;\n  var v=n.nodeValue;if(!v||(v.indexOf(FI)<0&&v.indexOf(OU)<0))return;\n  if(skip(par))return;\n  if(par.querySelector&&par.querySelector('.yk-hv'))return;\n  var parts=v.split(/([\\u2665\\u2661])/),frag=document.createDocumentFragment(),touched=false;\n  for(var j=0;j<parts.length;j++){var pt=parts[j];\n   if(pt===FI||pt===OU){touched=true;var sp=document.createElement('span');sp.className='yk-hv'+(pt===OU?' o':'');frag.appendChild(sp)}\n   else if(pt)frag.appendChild(document.createTextNode(pt))}\n  if(touched){TCH=1;par.replaceChild(frag,n)}\n }\n function solo(p){\n  if(!p||p.nodeType!==1)return;\n  var hs=p.querySelectorAll('.yk-hv'),i;\n  for(i=0;i<hs.length;i++){var par=hs[i].parentNode;\n   if(par&&par.nodeType===1){var t=(par.textContent||'').trim();\n    if(t===''){if(!hs[i].classList.contains('solo'))hs[i].classList.add('solo')}\n    else if(hs[i].classList.contains('solo'))hs[i].classList.remove('solo')}}\n }\n function scan(root){\n  if(!root||!root.isConnected)return;\n  var el=root.nodeType===1?root:root.parentNode;\n  if(!el||el.nodeType!==1||el.classList&&el.classList.contains('yk-hv'))return;\n  if(root.nodeType===3){fixText(root)}\n  else{\n   var w=document.createTreeWalker(root,4,null),list=[],x;\n   while((x=w.nextNode())){var s=x.nodeValue;if(s&&(s.indexOf(FI)>=0||s.indexOf(OU)>=0))list.push(x)}\n   for(var i=0;i<list.length;i++)fixText(list[i]);\n  }\n            if(!TCH)return;TCH=0;\n            solo(el);if(el.parentNode&&el.parentNode.nodeType===1&&el.parentNode!==document.body)solo(el.parentNode);\n }\n function mark(n){if(!n||!n.isConnected)return;if(n.nodeType===1&&n.classList.contains('yk-hv'))return;try{scan(n)}catch(e){}}\n function run(){mark(document.body)}\n window.YKHeartAll=function(){try{run()}catch(e){}};\n var dirty=new Set(),dt=null;\n function flush(){dt=null;if(window.__ykScrolling){dt=setTimeout(flush,150);return}var a=Array.from(dirty);dirty.clear();var B=6;\n  for(var i=0;i<a.length;i++){try{scan(a[i])}catch(e){}\n   if(i===B-1&&a.length>B){for(var j=i+1;j<a.length;j++)dirty.add(a[j]);dt=setTimeout(flush,0);break}}}\n function defer(n){dirty.add(n);if(!dt)dt=setTimeout(flush,60)}\n function start(){\n  try{new MutationObserver(function(ms){\n   /* idle: fix the node now, before the next paint, so a tapped heart never shows the old glyph.\n      scrolling: batch it, because the list re-renders rows every frame and a full scan there is the freeze. */\n   var now=!window.__ykScrolling,budget=4;if(document.hidden)return;\n   var seen=new Set();\n   for(var i=0;i<ms.length;i++){var m=ms[i];\n    try{var tt=m.target;if(tt&&tt.nodeType===1&&tt.closest&&!tt.closest('#list')&&!tt.closest('#ql')&&!tt.closest('#q-lib'))continue}catch(_){}\n    if(m.type==='characterData'){var tg=m.target;if(!seen.has(tg)){seen.add(tg);if(now&&budget-->0)mark(tg);else defer(tg)}}\n    else for(var j=0;j<m.addedNodes.length;j++){var n=m.addedNodes[j];if((n.nodeType===1||n.nodeType===3)&&!seen.has(n)){seen.add(n);if(now&&budget-->0)mark(n);else defer(n)}}}\n  }).observe(document.body,{childList:true,subtree:true,characterData:true})}catch(e){}\n  run()}\n if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();\n})()</script>\n",
   ""),
  ("drop-hrtfix", "<script id=\"yk-hrtfix\">\n(function(){\n var SVG='<svg class=\"ykhrt\" viewBox=\"0 0 24 24\" width=\"14\" height=\"14\" aria-hidden=\"true\" style=\"width:14px;height:14px;vertical-align:-2px;fill:currentColor;flex:none;display:inline-block\"><path d=\"M12 21s-7-4.6-9.2-9C1.2 8.5 3 5 6.5 5c2 0 3.4 1.1 4.2 2.2l1.3 1.7 1.3-1.7C14.1 6.1 15.5 5 17.5 5 21 5 22.8 8.5 21.2 12 19 16.4 12 21 12 21z\"/></svg>';\n function fix(el){\n  if(!el||el.querySelector('.ykhrt'))return;\n  var t=el.textContent||'';\n  var ch=t.indexOf('\\u2661')>-1?'\\u2661':(t.indexOf('\\u2665')>-1?'\\u2665':'');\n  if(!ch)return;\n  var parts=t.split(ch);\n  el.textContent='';\n  parts.forEach(function(seg,i){\n   if(i){var w=document.createElement('span');w.innerHTML=SVG;el.appendChild(w.firstChild);}\n   if(seg)el.appendChild(document.createTextNode(seg));\n  });\n }\n function run(){\n  fix(document.getElementById('yk-abt'));\n  var f=document.getElementById('yk-favs');\n  if(f)f.querySelectorAll('.hint').forEach(fix);\n }\n run();\n try{var mo=new MutationObserver(run);\n  ['yk-abt','yk-favs'].forEach(function(id){var e=document.getElementById(id);if(e)mo.observe(e,{childList:true,subtree:true,characterData:true})});\n }catch(e){}\n})();\n</script>\n",
   ""),
  ("add-icons", "<script>/* yk-heart: pure-CSS heart",
   "<script>/* yk-heart: pure-CSS heart"),
  ("run-observer-narrow", " try{new MutationObserver(later).observe(document.documentElement,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:['class','data-f','data-theme','data-skin','hidden','aria-pressed']})}catch(e){}",
   " try{var _mo=new MutationObserver(later),_o={childList:true,subtree:true,attributes:true,attributeFilter:['class','aria-pressed']},_seen=[];var _att=function(){['r-stations','yk-favs'].forEach(function(id){var el=document.getElementById(id);if(el&&_seen.indexOf(id)<0){_seen.push(id);_mo.observe(el,_o)}})};_att();document.addEventListener('DOMContentLoaded',_att);document.addEventListener('click',_att,true);}catch(e){}"),
  ("row-title-noscroll", "li .n b{display:block;overflow-x:auto;overflow-y:hidden;white-space:nowrap;text-overflow:clip;scrollbar-width:none;-webkit-overflow-scrolling:touch;touch-action:pan-x pan-y}",
   "li .n b{display:block;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;scrollbar-width:none}"),
  ("row-title-ell-lib", "#t-lib#t-lib#t-lib #list#list#list li>.n>b{text-overflow:clip!important}",
   "#t-lib#t-lib#t-lib #list#list#list li>.n>b{text-overflow:ellipsis!important}"),
  ("row-title-ell-ql", "#ql#ql li>.n>b{text-overflow:clip!important}",
   "#ql#ql li>.n>b{text-overflow:ellipsis!important}"),
  ("rsrch-tick-idle", "function tick(){try{\n var r=document.getElementById('q-reciter-results');\n var on=!!(r&&!r.hidden&&r.children.length);",
   "function tick(){try{\n var r=document.getElementById('q-reciter-results');\n var on=!!(r&&!r.hidden&&r.children.length);\n if(!on){if(document.body.classList.contains('yk-rsearch'))document.body.classList.remove('yk-rsearch');return}"),
  ("rsrch-rbot-on-el", "var n=nav();if(n){var v=Math.round(window.innerHeight-n.top+8)+'px';\n if(v!==document.documentElement.style.getPropertyValue('--yk-rbot'))document.documentElement.style.setProperty('--yk-rbot',v)}",
   "var n=nav();if(n){var v=Math.round(window.innerHeight-n.top+8)+'px';\n if(v!==r.style.getPropertyValue('--yk-rbot'))r.style.setProperty('--yk-rbot',v)}"),
  ("ql-cv", "#ql li{touch-action:pan-y}",
   "#ql li{touch-action:pan-y;content-visibility:visible;contain-intrinsic-size:auto var(--yk-rowh,59px)}"),
  ("ql-rowh", "if(rq._qi!==qi){rq._qi=qi;qCenter()}else ul.scrollTop=keepTop;",
   "try{var __f=ul.firstElementChild;if(__f){var __c=getComputedStyle(__f),__v=__f.offsetHeight-((parseFloat(__c.paddingTop)||0)+(parseFloat(__c.paddingBottom)||0)+(parseFloat(__c.borderTopWidth)||0)+(parseFloat(__c.borderBottomWidth)||0));if(__v>4){__v=Math.round(__v);if(__v!==rq._rh){rq._rh=__v;ul.style.setProperty('--yk-rowh',__v+'px')}}}}catch(_){}\nif(!rq._rhOn){rq._rhOn=1;addEventListener('resize',function(){try{var f=ul.firstElementChild;if(!f)return;var c=getComputedStyle(f),v=f.offsetHeight-((parseFloat(c.paddingTop)||0)+(parseFloat(c.paddingBottom)||0)+(parseFloat(c.borderTopWidth)||0)+(parseFloat(c.borderBottomWidth)||0));if(!(v>4))return;v=Math.round(v);if(v!==rq._rh){rq._rh=v;ul.style.setProperty('--yk-rowh',v+'px')}}catch(_){}})}\nif(rq._qi!==qi){rq._qi=qi;qCenter()}else ul.scrollTop=keepTop;"),
  ("shape-sweep", " function sweep(){\n  if(window.__ykScrolling){clearTimeout(t);t=setTimeout(sweep,300);return}\n  glow();\n  var sq=document.documentElement.getAttribute('data-shape')==='square';\n  var els=document.querySelectorAll('button,.play-circle,.pla,.pla-play,.pv-number,#yk-qrow button,.tr button');\n  for(var i=0;i<els.length;i++){var e=els[i];if(e.tagName==='INPUT')continue;\n   if(sq){ if(circ(e)) e.style.setProperty('border-radius','12px','important'); }\n   else { if(e.style.getPropertyValue('border-radius')) e.style.removeProperty('border-radius'); }\n  }\n }\n var t=null;\n function later(){clearTimeout(t);t=setTimeout(sweep,250);}\n document.addEventListener('click',later,true);\n document.addEventListener('DOMContentLoaded',function(){setTimeout(sweep,800)});\n try{new MutationObserver(later).observe(document.documentElement,{childList:true,subtree:true});}catch(e){}\n setTimeout(sweep,1200);setTimeout(sweep,2500);setTimeout(sweep,5000);",
   " var done=new WeakSet(),mode='',busy=0;\n function sweep(){\n  if(window.__ykScrolling){clearTimeout(t);t=setTimeout(sweep,300);return}\n  if(busy)return;busy=1;\n  try{\n   glow();\n   var sq=document.documentElement.getAttribute('data-shape')==='square',m=sq?'sq':'rd';\n   if(m!==mode){mode=m;done=new WeakSet()}\n   var els=document.querySelectorAll('button,.play-circle,.pla,.pla-play,.pv-number,#yk-qrow button,.tr button');\n   for(var i=0;i<els.length;i++){var e=els[i];if(e.tagName==='INPUT')continue;\n    if(done.has(e))continue;\n    if(sq){ if(!e.offsetWidth||!e.offsetHeight)continue;\n     if(circ(e)) e.style.setProperty('border-radius','12px','important'); done.add(e); }\n    else { if(e.style.getPropertyValue('border-radius')) e.style.removeProperty('border-radius'); done.add(e); }\n   }\n  }catch(_){}\n  busy=0;\n }\n var t=null;\n function later(){clearTimeout(t);t=setTimeout(sweep,800);}\n document.addEventListener('click',later,true);\n document.addEventListener('DOMContentLoaded',function(){setTimeout(sweep,800)});\n function wch(el){if(!el)return;try{new MutationObserver(later).observe(el,{childList:true,subtree:true})}catch(_){}}\n wch(document.getElementById('ql'));wch(document.getElementById('list'));wch(document.getElementById('yk-qrow'));\n try{new MutationObserver(function(){wch(document.getElementById('yk-qrow'))}).observe(document.body,{childList:true});}catch(_){}\n try{new MutationObserver(later).observe(document.documentElement,{attributes:true,attributeFilter:['data-shape']});}catch(_){}\n try{var __ys=window.ykShape;if(typeof __ys==='function')window.ykShape=function(){var r=__ys.apply(this,arguments);later();return r}}catch(_){}\n setTimeout(sweep,1200);setTimeout(sweep,2500);setTimeout(sweep,5000);"),
  ("shape-css-pp", '<style id="yk-head-style">',
   '<style id="yk-head-style">html[data-shape="square"] body .tr button#pp#pp#pp{border-radius:12px!important}'),
  ("shape-nosweep", " var done=new WeakSet(),mode='',busy=0;\n function sweep(){\n  if(window.__ykScrolling){clearTimeout(t);t=setTimeout(sweep,300);return}\n  if(busy)return;busy=1;\n  try{\n   glow();\n   var sq=document.documentElement.getAttribute('data-shape')==='square',m=sq?'sq':'rd';\n   if(m!==mode){mode=m;done=new WeakSet()}\n   var els=document.querySelectorAll('button,.play-circle,.pla,.pla-play,.pv-number,#yk-qrow button,.tr button');\n   for(var i=0;i<els.length;i++){var e=els[i];if(e.tagName==='INPUT')continue;\n    if(done.has(e))continue;\n    if(sq){ if(!e.offsetWidth||!e.offsetHeight)continue;\n     if(circ(e)) e.style.setProperty('border-radius','12px','important'); done.add(e); }\n    else { if(e.style.getPropertyValue('border-radius')) e.style.removeProperty('border-radius'); done.add(e); }\n   }\n  }catch(_){}\n  busy=0;\n }\n var t=null;\n function later(){clearTimeout(t);t=setTimeout(sweep,800);}\n document.addEventListener('click',later,true);\n document.addEventListener('DOMContentLoaded',function(){setTimeout(sweep,800)});\n function wch(el){if(!el)return;try{new MutationObserver(later).observe(el,{childList:true,subtree:true})}catch(_){}}\n wch(document.getElementById('ql'));wch(document.getElementById('list'));wch(document.getElementById('yk-qrow'));\n try{new MutationObserver(function(){wch(document.getElementById('yk-qrow'))}).observe(document.body,{childList:true});}catch(_){}\n try{new MutationObserver(later).observe(document.documentElement,{attributes:true,attributeFilter:['data-shape']});}catch(_){}\n try{var __ys=window.ykShape;if(typeof __ys==='function')window.ykShape=function(){var r=__ys.apply(this,arguments);later();return r}}catch(_){}\n setTimeout(sweep,1200);setTimeout(sweep,2500);setTimeout(sweep,5000);",
   " var t=null;\n function later(){clearTimeout(t);t=setTimeout(glow,120);}\n document.addEventListener('click',later,true);\n document.addEventListener('DOMContentLoaded',function(){setTimeout(glow,800)});\n try{new MutationObserver(later).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme','data-skin','data-shape','style']});}catch(_){}\n setTimeout(glow,1200);setTimeout(glow,2500);setTimeout(glow,5000);"),
  ('pp-square-apply', "if(s==='square')d.setAttribute('data-shape','square');else d.removeAttribute('data-shape');\n  var bs=document.querySelectorAll('#yk-shape-row button');",
   "if(s==='square')d.setAttribute('data-shape','square');else d.removeAttribute('data-shape');\n  var p=document.getElementById('pp');if(p&&p.style){if(s==='square')p.style.setProperty('border-radius','12px','important');else p.style.removeProperty('border-radius')}\n  var bs=document.querySelectorAll('#yk-shape-row button');"),
  ('pp-square-skin', "'border-radius':'50%'}[k],'important')",
   "'border-radius':(document.documentElement.getAttribute('data-shape')==='square'?'12px':'50%')}[k],'important')"),
  ('pull-skip-scroll', 'function pull(){try{if(window.YK&&YK.radioSleepLeft){',
   'function pull(){if(window.__ykScrolling)return;try{if(window.YK&&YK.radioSleepLeft){'),
  ('drawsleep-sig', "function drawSleep(){$('slp-t').textContent=",
   "function drawSleep(){const __sg=left+'|'+(bad?1:0)+'|'+(isEn()?1:0);if(__sg===drawSleep.__sg)return;drawSleep.__sg=__sg;$('slp-t').textContent="),
  ('onlempty-cache', '(function(){\n function upd(){',
   '(function(){\n var cand=null,mo=null;\n function upd(){'),
  ('onlempty-body', " function upd(){\n  var onl=document.getElementById('onl'); if(!onl)return;\n  /* count rows by DOM children, never by their rects: hiding the list would\n     zero every row's rect and lock it hidden for good (that killed online search) */\n  var vis=onl.children.length;\n  var v=vis===0?'1':'0';\n  if(onl.getAttribute('data-ykempty')!==v)onl.setAttribute('data-ykempty',v);\n  /* sticky bottom cap draws a 2nd thin theme line under short lists: show it only when the list runs past the screen */\n  var cap=onl.getBoundingClientRect().bottom>window.innerHeight-60?'1':'0';\n  if(onl.getAttribute('data-ykcap')!==cap)onl.setAttribute('data-ykcap',cap);\n  if(vis===0){\n   onl.style.setProperty('border','0','important');\n   onl.style.setProperty('box-shadow','none','important');\n   onl.style.setProperty('margin','0','important');\n  }else{\n   ['display','border','box-shadow','height','margin'].forEach(function(k){if(onl.style.getPropertyValue(k))onl.style.removeProperty(k);});\n  }\n  try{\n   var sec=document.getElementById('t-online');\n   if(sec){\n    var cand=sec.querySelectorAll('div,ul,p,section,details');\n    for(var j=0;j<cand.length;j++){\n     var el=cand[j],rc=el.getBoundingClientRect(),cs=getComputedStyle(el);\n     if(vis===0&&rc.height<=3&&rc.width>300&&(parseFloat(cs.borderBottomWidth)>0||parseFloat(cs.borderTopWidth)>0)){\n      el.style.setProperty('border-top-width','0','important');\n      el.style.setProperty('border-bottom-width','0','important');\n      el.setAttribute('data-ykline','1');\n     }else if(vis>0&&el.getAttribute('data-ykline')==='1'){\n      el.style.removeProperty('border-top-width');\n      el.style.removeProperty('border-bottom-width');\n      el.removeAttribute('data-ykline');\n     }\n    }\n   }\n  }catch(e){}\n }\n",
   ' function upd(){\n  if(window.__ykScrolling)return;\n  var onl=document.getElementById(\'onl\'); if(!onl)return;\n  var sec=document.getElementById(\'t-online\');\n  if(sec&&(sec.hidden||sec.offsetParent===null))return;\n  /* count rows by DOM children, never by their rects: hiding the list would\n     zero every row\'s rect and lock it hidden for good (that killed online search) */\n  var vis=onl.children.length;\n  var v=vis===0?\'1\':\'0\';\n  if(onl.getAttribute(\'data-ykempty\')!==v)onl.setAttribute(\'data-ykempty\',v);\n  /* sticky bottom cap draws a 2nd thin theme line under short lists: show it only when the list runs past the screen */\n  var cap=onl.getBoundingClientRect().bottom>window.innerHeight-60?\'1\':\'0\';\n  if(onl.getAttribute(\'data-ykcap\')!==cap)onl.setAttribute(\'data-ykcap\',cap);\n  if(vis===0){\n   onl.style.setProperty(\'border\',\'0\',\'important\');\n   onl.style.setProperty(\'box-shadow\',\'none\',\'important\');\n   onl.style.setProperty(\'margin\',\'0\',\'important\');\n  }else{\n   [\'display\',\'border\',\'box-shadow\',\'height\',\'margin\'].forEach(function(k){if(onl.style.getPropertyValue(k))onl.style.removeProperty(k);});\n  }\n  try{\n   if(sec){\n    if(!cand){cand=sec.querySelectorAll(\'div,ul,p,section,details\');\n     if(!mo){try{mo=new MutationObserver(function(){cand=null});mo.observe(sec,{childList:true,subtree:true})}catch(_){}}}\n    if(vis===0){\n     for(var j=0;j<cand.length;j++){\n      var el=cand[j],rc=el.getBoundingClientRect();\n      if(rc.height<=3&&rc.width>300){\n       var cs=getComputedStyle(el);\n       if(parseFloat(cs.borderBottomWidth)>0||parseFloat(cs.borderTopWidth)>0){\n        el.style.setProperty(\'border-top-width\',\'0\',\'important\');\n        el.style.setProperty(\'border-bottom-width\',\'0\',\'important\');\n        el.setAttribute(\'data-ykline\',\'1\');\n       }\n      }\n     }\n    }else{\n     var mk=sec.querySelectorAll(\'[data-ykline="1"]\');\n     for(var k2=0;k2<mk.length;k2++){\n      var e2=mk[k2];\n      e2.style.removeProperty(\'border-top-width\');\n      e2.style.removeProperty(\'border-bottom-width\');\n      e2.removeAttribute(\'data-ykline\');\n     }\n    }\n   }\n  }catch(e){}\n }\n'),
  ('radio-accent', "  var bs=document.querySelectorAll('#r-stations .station .play-circle,.station .play-circle');",
   "  var bs=document.querySelectorAll('#r-stations .station .play-circle,.station .play-circle');var ac=accent();"),
  ('accent-once', "st.setProperty('color',accent(),'important');",
   "st.setProperty('color',ac,'important');"),
])
log+=patch('yk57.js',[
  ('sf-gate', "setInterval(sf,300);sf();wire()",
   "setInterval(function(){if(window.__ykScrolling)return;sf()},300);sf();wire()"),
  ('fit-gate', "setInterval(fit,500);fit();window.ykFit=fit",
   "setInterval(function(){if(window.__ykScrolling)return;fit()},500);fit();window.ykFit=fit"),
  ('fit-sig', "function fit(){if(document.documentElement.dataset.ykvar!=='3')return;const t=document.getElementById('t-play'),n=document.querySelector('nav');if(!t||!n)return;",
   "function fit(){if(document.documentElement.dataset.ykvar!=='3')return;const t=document.getElementById('t-play'),n=document.querySelector('nav');if(!t||!n)return;var qc=document.querySelector('#t-play>.card:nth-child(2)');var sig=[innerWidth,innerHeight,(window.visualViewport?Math.round(visualViewport.height):0),document.documentElement.dataset.yksheet||'',qc?(qc.dataset.open||'0'):'-',t.hidden?1:0].join('|');if(!(qc&&qc.dataset.open==='1')&&sig===window.__ykPfitSig&&Date.now()-(window.__ykPfitT||0)<4000)return;window.__ykPfitSig=sig;window.__ykPfitT=Date.now();"),
  ('tp-raf', "if(tp)new MutationObserver(()=>{if(tp.hidden===__tpH)return;__tpH=tp.hidden;if(tp.hidden)return;if(window.ykFit)window.ykFit();",
   "if(tp)new MutationObserver(()=>{if(tp.hidden===__tpH)return;__tpH=tp.hidden;if(tp.hidden)return;if(window.__ykTpQ)return;window.__ykTpQ=1;requestAnimationFrame(function(){window.__ykTpQ=0;if(window.ykFit)window.ykFit();"),
  ('tp-raf-close', "}else sf()}).observe(tp,", "}else sf()})}).observe(tp,"),
  ('sf-gate', "function sf(){if(document.documentElement.dataset.yksheet!=='1')return;",
   "function sf(){if(document.documentElement.dataset.yksheet!=='1')return;\n var __q0=document.querySelector('#t-play>.card:nth-child(2)'),__tp=document.getElementById('t-play');\n var __sg=[innerWidth,innerHeight,(window.visualViewport?Math.round(visualViewport.height):0),document.documentElement.dataset.yksheet||'',document.documentElement.dataset.ykstop||'0',document.documentElement.lang||'',document.documentElement.dataset.theme||'',document.documentElement.dataset.skin||'',__q0?(__q0.dataset.open||'0'):'-',__tp&&__tp.hidden?1:0].join('|');\n if(!(__q0&&__q0.dataset.open==='1')&&__sg===window.__ykSfSig&&Date.now()-(window.__ykSfT||0)<4000)return;\n window.__ykSfSig=__sg;window.__ykSfT=Date.now();"),
  ('onl-observe', "new MutationObserver(sch).observe(document.body,{childList:true,subtree:true,attributes:true,attributeFilter:['hidden','class','open']});",
   "new MutationObserver(sch).observe(document.getElementById('t-online')||document.getElementById('onl')||document.body,{childList:true,subtree:true,attributes:true,attributeFilter:['hidden','class','open']});"),
  ("fh-on", "h.textContent=on?'\\u2665':'\\u2661';h.setAttribute('aria-pressed',String(on));",
   "h.textContent='';h.setAttribute('aria-pressed',String(on));"),
  ("fh-click", "h.textContent=now?'\\u2665':'\\u2661';h.setAttribute('aria-pressed',String(now));",
   "h.textContent='';h.setAttribute('aria-pressed',String(now));"),
  ("fh-604", "h.textContent=favs.includes(x.id)?'\\u2665':'\\u2661';",
   "h.textContent='';"),
  ("summary", "fv.querySelector(':scope>summary .t').textContent='\\u2665 '+(fv._cur?fv._cur:(a?'مفضلتي':'My favourites'));",
   "fv.querySelector(':scope>summary .t').innerHTML=HV+' '+(fv._cur?fv._cur:(a?'مفضلتي':'My favourites'));"),
  ("empty", "const empty=t=>{const p=document.createElement('p');p.className='yk-empty';p.textContent=t;return p};",
   "const empty=t=>{const p=document.createElement('p');p.className='yk-empty';p.innerHTML=YKHX(t);return p};"),
  ("hint-singer", "'اضغط \\u2661 جنب أي مطرب (ألبوماتي) عشان يظهر هنا':'Tap \\u2661 next to an Albumaty singer to show him here'",
   "'اضغط {h} جنب أي مطرب (ألبوماتي) عشان يظهر هنا':'Tap {h} next to an Albumaty singer to show him here'"),
  ("hint-song", "'اضغط \\u2661 جنب أي أغنية (ألبوماتي) عشان تظهر هنا':'Tap \\u2661 next to an Albumaty song to show it here'",
   "'اضغط {h} جنب أي أغنية (ألبوماتي) عشان تظهر هنا':'Tap {h} next to an Albumaty song to show it here'"),
  ("dataf", "if(f){f.dataset.f=/^♥/.test(T(f))?'1':'0';f.setAttribute('aria-label',T(f).replace(/^[♡♥]\\s*/,''))}",
   "if(f){f.dataset.f=f.classList.contains('on')?'1':'0';f.setAttribute('aria-label',T(f))}"),
  ("favb907", "b.textContent='\\u2665';b.setAttribute('aria-label','My favourites');",
   "b.textContent='';b.setAttribute('aria-label','My favourites');"),
  ("drop-mo", "function fix(){const t=document.querySelector('#yk-favs>summary .t');if(!t)return;const n=t.firstChild;if(n&&n.nodeType===3&&n.nodeValue.charAt(0)==='\\u2665'){const sp=document.createElement('span');sp.className='yk-hv';n.nodeValue=n.nodeValue.replace(/^\\u2665\\s*/,'');t.insertBefore(sp,n)}}\nnew MutationObserver(fix).observe(document.body,{childList:true,subtree:true,characterData:true});\nsetInterval(fix,300);fix();\n",
   ""),
  ('st-visible', "function st(){const p=document.getElementById('bgst');if(!p)return;",
   "function st(){const p=document.getElementById('bgst');if(!p||!p.offsetParent)return;"),
])
log+=patch('dots.js',[
  ('dots-gate', "if(n!==__dsig){__dsig=n;apply()}},900)",
   "if(window.__ykScrolling)return;if(n!==__dsig){__dsig=n;apply()}},900)"),
])
log+=patch('playback-rows.js',[
  ('pp-sig-head', " function pp(){\n  var e=document.getElementById('pp');if(!e||!e.style)return;\n  css();own.add(e.style);\n  document.documentElement.style.setProperty('--yk-rgb',rgb());",
   " var lastSig='',dirty=true,cRgb='';\n function pp(){\n  var e=document.getElementById('pp');if(!e||!e.style)return;\n  if(dirty){cRgb=rgb();dirty=false;lastSig=''}\n  var au=document.querySelector('audio');var on=!!(au&&!au.paused&&!au.ended&&au.readyState>1);\n  var sig=on+'|'+cRgb+'|'+e.getAttribute('style');if(sig===lastSig)return;\n  css();own.add(e.style);\n  document.documentElement.style.setProperty('--yk-rgb',cRgb);"),
  ('pp-sig-tail', "  SP.call(e.style,'box-shadow',SH,'important');\n  internal=false;\n  st();\n }",
   "  SP.call(e.style,'box-shadow',SH,'important');\n  internal=false;\n  st();\n  lastSig=on+'|'+cRgb+'|'+e.getAttribute('style');\n }"),
  ('pp-theme-obs', " try{new MutationObserver(later).observe(document.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:['data-shape','data-skin','style','class']})}catch(e){}",
   " try{new MutationObserver(later).observe(document.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:['data-shape','data-skin','style','class']})}catch(e){}\n try{new MutationObserver(function(){dirty=true;later()}).observe(document.documentElement,{attributes:true,attributeFilter:['data-theme','data-skin','data-shape']})}catch(e){}"),
])
print('scrollfix',' '.join(log))
PYSCROLL
python3 - <<'PYKILL'
import re
p='src/app/src/main/assets/www/index.html'
t=open(p,encoding='utf-8').read()
t2,n=re.subn(r'<script>/\* yk-heartall:.*?</script>\n?','',t,flags=re.S)
assert n==1,'heartall blocks found: %d'%n
open(p,'w',encoding='utf-8').write(t2)
print('heartall removed: %d -> %d chars'%(len(t),len(t2)))
PYKILL
grep -q "#r-stations .fav-heart" src/app/src/main/assets/www/index.html || { echo "heart-narrow not applied"; exit 1; }
grep -q "__ykSfSig" src/app/src/main/assets/www/yk57.js || { echo "sf-gate not applied"; exit 1; }
grep -q "getElementById('t-online')||document.getElementById('onl')" src/app/src/main/assets/www/yk57.js || { echo "onl-observe not applied"; exit 1; }
grep -q "__ykCapSig" src/app/src/main/assets/www/index.html || { echo "cap-gate not applied"; exit 1; }
grep -q "__ykPfitSig" src/app/src/main/assets/www/yk57.js || { echo "fit-sig not applied"; exit 1; }
grep -q "__ykTpQ" src/app/src/main/assets/www/yk57.js || { echo "tp-raf not applied"; exit 1; }
grep -qF 'id="yk-hicons"' src/app/src/main/assets/www/index.html || { echo "yk-hicons not applied"; exit 1; }
grep -qF 'if(window.__ykScrolling)return;n.__ykLp=1' src/app/src/main/assets/www/index.html || { echo "long-press scroll guard not applied"; exit 1; }
python3 - <<'PYORD'
t=open('src/app/src/main/assets/www/index.html',encoding='utf-8').read()
i=t.find('id="yk-hicons"'); j=t.find('function buildFav')
assert i>0 and j>0 and i<j, 'yk-hicons must load before buildFav (%d vs %d)'%(i,j)
print('icons-before-use ok', i, '<', j)
PYORD
grep -qF 'class="yk-hv"' src/app/src/main/assets/www/index.html || { echo "no static drawn heart"; exit 1; }
grep -qF 'innerHTML=YKHX(t)' src/app/src/main/assets/www/yk57.js || { echo "yk57 hint heart missing"; exit 1; }
grep -qF "f.dataset.f=f.classList.contains('on')" src/app/src/main/assets/www/yk57.js || { echo "data-f not fixed"; exit 1; }
grep -q "function start(){" src/app/src/main/assets/www/index.html && { echo "heartall still present"; exit 1; }
grep -q "yk-hrtfix" src/app/src/main/assets/www/index.html && { echo "hrtfix still present"; exit 1; }
python3 - <<'PYH'
import sys
bad=0
for p in ['src/app/src/main/assets/www/index.html','src/app/src/main/assets/www/yk57.js']:
    t=open(p,encoding='utf-8').read()
    n=t.count('\u2665')+t.count('\u2661')
    if n:
        print('glyph still in',p,n); bad=1
print('glyph check done, bad=%d'%bad)
sys.exit(1 if bad else 0)
PYH
echo "drawn hearts only: $(grep -c 'class=\"yk-hv\"' src/app/src/main/assets/www/index.html) spans"
grep -qF "function pull(){if(window.__ykScrolling)return;" src/app/src/main/assets/www/index.html || { echo 'pull gate missing'; exit 1; }
grep -qF "drawSleep.__sg" src/app/src/main/assets/www/index.html || { echo 'drawSleep sig missing'; exit 1; }
grep -qF "!p.offsetParent" src/app/src/main/assets/www/yk57.js || { echo 'st visible gate missing'; exit 1; }
grep -qF "lastSig" src/app/src/main/assets/www/playback-rows.js || { echo 'pp sig missing'; exit 1; }
grep -qF "var cand=null,mo=null;" src/app/src/main/assets/www/index.html || { echo 'onlempty cache missing'; exit 1; }
grep -qF "if(sec&&(sec.hidden||sec.offsetParent===null))return;" src/app/src/main/assets/www/index.html || { echo 'onlempty visibility gate missing'; exit 1; }
grep -qF "st.setProperty('color',ac,'important');" src/app/src/main/assets/www/index.html || { echo 'accent-once missing'; exit 1; }
grep -qF '#ql li{touch-action:pan-y;content-visibility:visible;' src/app/src/main/assets/www/index.html || { echo 'cv visible missing'; exit 1; }
node --check src/app/src/main/assets/www/yk57.js && echo "yk57 syntax ok"

)

# ---- Shape system static (replace at source, no appended overrides)
(
set -e
cd src/app/src/main/assets/www
printf '%s' 'PHNjcmlwdCBpZD0ieWstdGhlbWV2YWxzIj4vKiBvbmUgcGxhY2UgY29tcHV0ZXMgZXZlcnkgdGhlbWUgdmFsdWU6IHRoZSBoZWFkIHVzZXMgaXQgYmVmb3JlIHRoZSBmaXJzdCBmcmFtZSwgdGhlbWUoKSBhbmQgdGhlIHBhbGV0dGUgdXNlIHRoZSBzYW1lIGZ1bmN0aW9uICovCnZhciBZS19USEVNRT0oZnVuY3Rpb24oKXsKIHZhciBoeD1mdW5jdGlvbihoKXtyZXR1cm5bMSwzLDVdLm1hcChmdW5jdGlvbihpKXtyZXR1cm4gcGFyc2VJbnQoaC5zbGljZShpLGkrMiksMTYpfSl9OwogdmFyIExVPWZ1bmN0aW9uKGgpe3ZhciByPWh4KGgpLm1hcChmdW5jdGlvbih2KXt2Lz0yNTU7cmV0dXJuIHY8PS4wMzkyOD92LzEyLjkyOk1hdGgucG93KCh2Ky4wNTUpLzEuMDU1LDIuNCl9KTtyZXR1cm4gLjIxMjYqclswXSsuNzE1MipyWzFdKy4wNzIyKnJbMl19OwogdmFyIENSPWZ1bmN0aW9uKGEsYil7YT1MVShhKTtiPUxVKGIpO2lmKGE8Yil7dmFyIHQ9YTthPWI7Yj10fXJldHVybihhKy4wNSkvKGIrLjA1KX07CiB2YXIgbWl4PWZ1bmN0aW9uKGgsdCxrKXt2YXIgVD1oeCh0KTtyZXR1cm4nIycraHgoaCkubWFwKGZ1bmN0aW9uKHYsaSl7cmV0dXJuIE1hdGgucm91bmQodisoVFtpXS12KSprKS50b1N0cmluZygxNikucGFkU3RhcnQoMiwnMCcpfSkuam9pbignJyl9OwogdmFyIFNVUkY9e2xpZ2h0OicjZmZmZmZmJyxkYXJrOicjMjAxYjNmJyxibGFjazonIzBiMGIxMCd9OwogdmFyIE1PREVTRVQ9WycnLCdsaWdodCcsJ2RhcmsnLCdibGFjayddOwogdmFyIExFR0FDWT17cm9zZTonbGlnaHQnLHlvdXNhOidibGFjayd9OwogZnVuY3Rpb24gc3VyZihtKXtpZihtKXJldHVybiBTVVJGW21dO3JldHVybiBtYXRjaE1lZGlhKCcocHJlZmVycy1jb2xvci1zY2hlbWU6ZGFyayknKS5tYXRjaGVzP1NVUkYuZGFyazpTVVJGLmxpZ2h0fQogZnVuY3Rpb24gYWRqKGMsczIsbil7dmFyIHQ9TFUoczIpPi40PycjMDAwMDAwJzonI2ZmZmZmZicsaz0wLHg9Yzt3aGlsZShDUih4LHMyKTxuJiZrPDEpe2srPS4wNTt4PW1peChjLHQsayl9cmV0dXJuIHh9CiBmdW5jdGlvbiBvbmMoeCl7cmV0dXJuIENSKHgsJyNmZmZmZmYnKT49Q1IoeCwnIzExMTExMScpPycjZmZmZmZmJzonIzExMTExMSd9CiBmdW5jdGlvbiBpbmsoaCl7cmV0dXJuIG9uYyhoKX0KIGZ1bmN0aW9uIG1vZGUobSl7aWYoTU9ERVNFVC5pbmRleE9mKG18fCcnKT49MClyZXR1cm4gbXx8Jyc7cmV0dXJuIExFR0FDWVttXXx8J2RhcmsnfQogZnVuY3Rpb24gcmdiKGgpe2g9KGh8fCcnKS50cmltKCk7aWYoaC5jaGFyQXQoMCk9PT0nIycpe2g9aC5zbGljZSgxKTtpZihoLmxlbmd0aD09PTMpaD1oWzBdK2hbMF0raFsxXStoWzFdK2hbMl0raFsyXTt2YXIgbj1wYXJzZUludChoLDE2KTtpZighaXNOYU4obikpcmV0dXJuKChuPj4xNikmMjU1KSsnLCcrKChuPj44KSYyNTUpKycsJysobiYyNTUpfXJldHVybiAnMjEzLDI1NCwwJ30KIHJldHVybiB7TFU6TFUsQ1I6Q1IsbWl4Om1peCxzdXJmOnN1cmYsYWRqOmFkaixvbmM6b25jLG1vZGU6bW9kZSwKICB2YWxzOmZ1bmN0aW9uKGMsbSl7bT1tb2RlKG0pO3ZhciB4PWFkaihjLHN1cmYobSksNC41KTtyZXR1cm4ge206bSxnYjp4LG9uOm9uYyh4KSxnYnQ6YWRqKGMsc3VyZihtKSw0LjUpLGdiZDphZGooYywnIzNiM2IzYicsNC41KSxwYWw6YyxwaW5rOmluayhjKSxyZ2I6cmdiKGFkaihjLCcjM2IzYjNiJyw0LjUpKX19fTsKfSkoKTsKKGZ1bmN0aW9uKCl7dHJ5ewogdmFyIGQ9ZG9jdW1lbnQuZG9jdW1lbnRFbGVtZW50OwogaWYoIWxvY2FsU3RvcmFnZS5nZXRJdGVtKCd5ay10aCcpKXtsb2NhbFN0b3JhZ2Uuc2V0SXRlbSgneWstdGgnLEpTT04uc3RyaW5naWZ5KHtjOicjRDVGRTAwJyxtOidibGFjayd9KSk7bG9jYWxTdG9yYWdlLnNldEl0ZW0oJ3lrLXNraW4nLCcxJyk7fQogdmFyIHQ9SlNPTi5wYXJzZShsb2NhbFN0b3JhZ2UuZ2V0SXRlbSgneWstdGgnKXx8J3t9Jyk7CiB2YXIgYz0vXiNbMC05YS1mXXs2fSQvaS50ZXN0KHQuY3x8JycpP3QuYzonI0Q1RkUwMCc7CiB2YXIgVj1ZS19USEVNRS52YWxzKGMsdC5tfHwnJyksc3Q9ZC5zdHlsZTsKIHN0LnNldFByb3BlcnR5KCctLWdiJyxWLmdiKTtzdC5zZXRQcm9wZXJ0eSgnLS1nYnQnLFYuZ2J0KTtzdC5zZXRQcm9wZXJ0eSgnLS1nYmQnLFYuZ2JkKTsKIHN0LnNldFByb3BlcnR5KCctLXlrcGFsJyxWLnBhbCk7c3Quc2V0UHJvcGVydHkoJy0tZ2JmaWxsJyxWLnBhbCk7c3Quc2V0UHJvcGVydHkoJy0teWtwaW5rJyxWLnBpbmspOwogc3Quc2V0UHJvcGVydHkoJy0tb24nLFYucGluayk7c3Quc2V0UHJvcGVydHkoJy0teWstcmdiJyxWLnJnYik7CiBpZihWLm0pZC5zZXRBdHRyaWJ1dGUoJ2RhdGEtdGhlbWUnLFYubSk7CiBpZihsb2NhbFN0b3JhZ2UuZ2V0SXRlbSgneWstc2hhcGUnKSE9PSdyb3VuZCcpZC5zZXRBdHRyaWJ1dGUoJ2RhdGEtc2hhcGUnLCdzcXVhcmUnKTsKIGlmKGxvY2FsU3RvcmFnZS5nZXRJdGVtKCd5ay1za2luJykmJlYubT09PSdibGFjaycpZC5zZXRBdHRyaWJ1dGUoJ2RhdGEtc2tpbicsJ3lvdXBybycpOwogdmFyIGxnPScnO3RyeXtsZz1KU09OLnBhcnNlKGxvY2FsU3RvcmFnZS5nZXRJdGVtKCd5ay1sYW5nJyl8fCciYXIiJyl9Y2F0Y2goXyl7bGc9J2FyJ30KIHZhciBlbj0obGc9PT0nZW4nKTtkLmxhbmc9ZW4/J2VuJzonYXInO2QuZGlyPWVuPydsdHInOidydGwnOwp9Y2F0Y2goZSl7fX0pKCk7PC9zY3JpcHQ+' | base64 -d > /tmp/ykboot.html
test -s /tmp/ykboot.html || { echo "shape: boot script did not decode"; exit 1; }
python3 - <<'PYSHAPE'
import io,sys,os
W='./'

def rd(f): return io.open(W+f,encoding='utf-8',newline='').read()
def wr(f,s): io.open(W+f,'w',encoding='utf-8',newline='').write(s)
def rep(s,a,b,label,n=1):
    c=s.count(a)
    if c!=n: raise SystemExit('ANCHOR %s expected %d found %d'%(label,n,c))
    return s.replace(a,b)
def cut(s,start_marker,end_marker,label,back_to=None):
    i=s.find(start_marker)
    if i<0: raise SystemExit('ANCHOR %s start missing'%label)
    if back_to:
        j=s.rfind(back_to,0,i)
        if j<0: raise SystemExit('ANCHOR %s back missing'%label)
        i=j
    j=s.find(end_marker,i)
    if j<0: raise SystemExit('ANCHOR %s end missing'%label)
    return s[:i]+s[j+len(end_marker):]

# ---------------- index.html ----------------
s=rd('index.html')

NEW_BOOT=io.open('/tmp/ykboot.html',encoding='utf-8').read().rstrip('\n')
i=s.find("<script>(function(){try{var d=document.documentElement;if(!localStorage.getItem('yk-th'))")
if i<0: raise SystemExit('ANCHOR head-boot start missing')
j=s.find('</script>',i)+len('</script>')
s=s[:i]+NEW_BOOT+s[j:]

old_helpers="""var hx=function(h){return[1,3,5].map(function(i){return parseInt(h.slice(i,i+2),16)})};
var LU=function(h){var r=hx(h).map(function(v){v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*r[0]+.7152*r[1]+.0722*r[2]};
var CR=function(a,b){a=LU(a);b=LU(b);if(a<b){var t=a;a=b;b=t}return(a+.05)/(b+.05)};
var mix=function(h,t,k){var T=hx(t);return'#'+hx(h).map(function(v,i){return Math.round(v+(T[i]-v)*k).toString(16).padStart(2,'0')}).join('')};
var SURF={light:'#ffffff',dark:'#201b3f',black:'#0b0b10'};
var MODESET=['','light','dark','black'];
var LEGACY={rose:'light',yousa:'black'};
function surf(m){if(m)return SURF[m];return matchMedia('(prefers-color-scheme:dark)').matches?SURF.dark:SURF.light}
function adj(c,s,n){var t=LU(s)>.4?'#000000':'#ffffff',k=0,x=c;while(CR(x,s)<n&&k<1){k+=.05;x=mix(c,t,k)}return x}
function onc(x){return CR(x,'#ffffff')>=CR(x,'#111111')?'#ffffff':'#111111'}
function mode(m){if(MODESET.indexOf(m||'')>=0)return m||'';return LEGACY[m]||'dark'}"""
s=rep(s,old_helpers,"var LU=YK_THEME.LU,CR=YK_THEME.CR,mix=YK_THEME.mix,surf=YK_THEME.surf,adj=YK_THEME.adj,onc=YK_THEME.onc,mode=YK_THEME.mode;",'helpers')

s=rep(s,"""  m=mode(m);
  var x=adj(c,surf(m),4.5);
  gbc=x;root.style.setProperty('--gb',x);root.style.setProperty('--on',onc(x));
  root.style.setProperty('--gbt',adj(c,surf(m),4.5));root.style.setProperty('--gbd',adj(c,'#3b3b3b',4.5));""",
"""  var V=YK_THEME.vals(c,m);
  m=V.m;var x=V.gb;
  gbc=x;root.style.setProperty('--gb',V.gb);root.style.setProperty('--on',V.pink);
  root.style.setProperty('--gbt',V.gbt);root.style.setProperty('--gbd',V.gbd);
  root.style.setProperty('--ykpal',V.pal);root.style.setProperty('--gbfill',V.pal);root.style.setProperty('--ykpink',V.pink);root.style.setProperty('--yk-rgb',V.rgb);""",'theme-vals')

s=rep(s,"""  function setPal(){ try{
      var t=JSON.parse(localStorage.getItem('yk-th')||'{}'),c=(t.c||'').trim();
      if(!/^#[0-9a-f]{6}$/i.test(c))return;
      var st=document.documentElement.style;
      st.setProperty('--ykpal',c);
      st.setProperty('--ykpink',ink(c));
      st.setProperty('--gbfill',c);
      st.setProperty('--on',ink(c));
    }catch(_){} }""",
"""  function setPal(){ try{
      var t=JSON.parse(localStorage.getItem('yk-th')||'{}'),c=(t.c||'').trim();
      if(!/^#[0-9a-f]{6}$/i.test(c))return;
      var V=YK_THEME.vals(c,t.m||''),st=document.documentElement.style;
      st.setProperty('--ykpal',V.pal);
      st.setProperty('--ykpink',V.pink);
      st.setProperty('--gbfill',V.pal);
      st.setProperty('--on',V.pink);
    }catch(_){} }""",'setPal')

s=rep(s,""" function pads(){var b=document.getElementById('onbt');if(b){b.style.setProperty('padding-inline','7px','important');b.style.setProperty('box-sizing','border-box','important')}
  var n=document.getElementById('on-artist-nav');if(n){n.style.setProperty('padding-inline','7px','important');n.style.setProperty('box-sizing','border-box','important')}}
""",'','pads')
s=rep(s,""" function radio(){
  var bs=document.querySelectorAll('#r-stations .station .play-circle,.station .play-circle');var ac=accent();
  for(var i=0;i<bs.length;i++){var e=bs[i];
   var st=e.style;
   st.setProperty('background-image','linear-gradient(180deg,#3c3c3c,#171717)','important');
   st.setProperty('background-color','transparent','important');
   st.setProperty('border','1px solid #eee','important');
   st.setProperty('border-radius','12px','important');
   st.setProperty('color',ac,'important');
   st.setProperty('box-shadow','inset 0 1px 0 rgba(255,255,255,.18)','important');
  }}
""",'','radio')
s=rep(s,"function run(){if(document.hidden||window.__ykScrolling)return;mark();pads();radio()}","function run(){if(document.hidden||window.__ykScrolling)return;mark()}",'run')

s=rep(s,"background-color:transparent!important;border:1px solid var(--gbfill,var(--gb))!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.26),inset 0 -1px 0 rgba(0,0,0,.5)!important;color:var(--gb)!important;width:44px!important",
      "background-color:transparent!important;border:1px solid var(--gbd,var(--gb))!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.26),inset 0 -1px 0 rgba(0,0,0,.5)!important;color:var(--gbd,var(--gb))!important;width:44px!important",'header-css',2)

s=cut(s,'<script>/* yk-hdrsync:','</script>','hdrsync')

i=s.find('<style id="yk-ppstyle">')
if i<0: raise SystemExit('ANCHOR yk-ppstyle missing')
j=s.find('</style>',i)+len('</style>')
s=s[:i]+'<style id="yk-ppstyle">html body .tr button#prev,html body .tr button#next{width:40px!important;height:40px!important;min-width:40px!important;min-height:40px!important;max-width:40px!important;max-height:40px!important;padding:0!important}html body .tr button#prev svg,html body .tr button#next svg{width:20px!important;height:20px!important}</style>'+s[j:]

i=s.find("var pp=$('pp');['color','box-shadow','border-radius'].forEach")
if i<0: raise SystemExit('ANCHOR theme-pp missing')
j=s.find("else pp.style.removeProperty(k)});",i)+len("else pp.style.removeProperty(k)});")
s=s[:i]+s[j:]

s=rep(s,"var p=document.getElementById('pp');if(p&&p.style){if(s==='square')p.style.setProperty('border-radius','12px','important');else p.style.removeProperty('border-radius')}",'','shape-apply-pp')

s=cut(s,'function glow(){','</script>','glow',back_to='<script>')

s=rep(s,"button:not(.on):not(.selected):not(.pri):not(.dng):not(.fav-heart):not(.pla-play):not(.pla):not(#slp-open):not(#lng):not(.slp-x):not(#wok):not(#upd-go):not(#fok):not(.big),main select{color:#f5f5f5!important}",
      "button:not(.on):not(.selected):not(.pri):not(.dng):not(.fav-heart):not(.pla-play):not(.pla):not(.play-circle):not(#pp):not(#slp-open):not(#lng):not(#drv):not(.slp-x):not(#wok):not(#upd-go):not(#fok):not(.big),main select{color:#f5f5f5!important}",'color-catchall')
s=rep(s,"main button:not(.on):not(.selected):not(.pri):not(.dng):not(.pv-button):not(.play-circle):not(.fav-heart):not(.pla-play):not(.pla):not(#slp-open):not(#lng):not(.slp-x)",
      "main button:not(.on):not(.selected):not(.pri):not(.dng):not(.pv-button):not(.play-circle):not(.fav-heart):not(.pla-play):not(.pla):not(#drv):not(#slp-open):not(#lng):not(.slp-x)",'bg-catchall')
s=rep(s,".play-circle{width:38px;height:38px;border:1px solid #eee;background:linear-gradient(#424242,#171717);color:var(--gb);font-size:0;box-shadow:none}",
      ".play-circle{width:38px;height:38px;border:1px solid #eee;background:linear-gradient(#424242,#171717);color:#f5f5f5;font-size:0;box-shadow:none}",'playcircle2')
s=rep(s,"html body .tr button#pp#pp#pp{position:relative!important;z-index:0!important;background-image:linear-gradient(rgba(255,255,255,0.18) 0%,rgba(255,255,255,0.06) 46%,rgba(255,255,255,0) 50%),linear-gradient(rgb(69,69,69),rgb(21,21,21))!important;background-color:transparent!important;border:1px solid #eee!important;box-shadow:rgba(255,255,255,0.26) 0px 1px 0px 0px inset,rgba(0,0,0,0.5) 0px -1px 0px 0px inset!important;width:54px!important;height:54px!important;min-width:54px!important;min-height:54px!important;color:var(--gbd,var(--gb))!important;border-radius:50%!important}",
      "html body .tr button#pp#pp#pp{position:relative!important;z-index:0!important;background-image:linear-gradient(rgba(255,255,255,0.18) 0%,rgba(255,255,255,0.06) 46%,rgba(255,255,255,0) 50%),linear-gradient(rgb(69,69,69),rgb(21,21,21))!important;background-color:transparent!important;border:1px solid #eee!important;box-shadow:rgba(255,255,255,0.26) 0px 1px 0px 0px inset,rgba(0,0,0,0.5) 0px -1px 0px 0px inset!important;width:54px!important;height:54px!important;min-width:54px!important;min-height:54px!important;color:var(--gb)!important;border-radius:50%!important}",'pp-color')
s=rep(s,':root[data-skin="youpro"] #hctl button{background:linear-gradient(180deg,#4a4d52,#26282b)!important;border:1px solid #9a9da3!important;color:var(--gb)!important}',
      ':root[data-skin="youpro"] #hctl button{background:linear-gradient(180deg,#4a4d52,#26282b)!important;border:1px solid var(--gbd,var(--gb))!important;color:var(--gb)!important}','hctl-border',2)
i=s.find('<style id="yk-accent">')
if i<0: raise SystemExit('ANCHOR yk-accent missing')
j=s.find('</style>',i)+len('</style>')
acc=s[i:j]
rule='html body .play-circle{background:var(--gbd,var(--gb))!important}'
if acc.count(rule)!=1: raise SystemExit('ANCHOR accent-play-circle missing')
acc=acc.replace(rule,'')
k=acc.find('>')+1
acc=acc[:k]+rule+acc[k:]
s=s[:i]+acc+s[j:]
wr('index.html',s)

# ---------------- yk57.js ----------------
y=rd('yk57.js')
y=rep(y,"html body #r-stations .station .play-circle{width:40px!important;height:40px!important;min-width:40px!important;min-height:40px!important;max-width:40px!important;max-height:40px!important;border-radius:50%!important;flex:0 0 40px!important;aspect-ratio:1/1;padding:0!important;box-sizing:border-box}",
      "html body #r-stations .station .play-circle{width:40px!important;height:40px!important;min-width:40px!important;min-height:40px!important;max-width:40px!important;max-height:40px!important;border-radius:12px!important;flex:0 0 40px!important;aspect-ratio:1/1;padding:0!important;box-sizing:border-box;background-image:linear-gradient(180deg,#3c3c3c,#171717)!important;background-color:transparent!important;border:1px solid #eee!important;color:var(--gbd,var(--gb))!important;box-shadow:inset 0 1px 0 rgba(255,255,255,.18)!important}",'yk-pc')
wr('yk57.js',y)

# ---------------- playback-rows.js ----------------
p=rd('playback-rows.js')
a=p.find(' var GRAD=')
if a<0: raise SystemExit('ANCHOR pr start missing')
b=p.find('setInterval(pp,250);')
if b<0: raise SystemExit('ANCHOR pr interval missing')
b=p.find('})();',b)+len('})();')
NEW_PR=''' /* the #pp / #prev / #next look is static CSS in index.html (style#yk-ppstyle); this file only carries the playing state */
 function st(){
  var p=document.getElementById('pp');if(!p)return;
  var au=document.querySelector('audio');
  var on=!!(au&&!au.paused&&!au.ended&&au.readyState>1);
  if(p.classList.contains('yk-play')!==on)p.classList.toggle('yk-play',on);
 }
 ['play','playing','pause','ended','emptied','loadstart'].forEach(function(ev){document.addEventListener(ev,function(){setTimeout(st,0)},true)});
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',st);else st();
})();'''
p=p[:a]+NEW_PR+p[b:]
wr('playback-rows.js',p)
print('patched ok')
PYSHAPE
grep -qF 'id="yk-themevals"' index.html || { echo 'shape: theme values block missing'; exit 1; }
grep -qF 'var LU=YK_THEME.LU' index.html || { echo 'shape: helpers not replaced'; exit 1; }
grep -qF 'YK_THEME.vals(c,m)' index.html || { echo 'shape: theme() not replaced'; exit 1; }
grep -qF 'function radio(){' index.html && { echo 'shape: radio() still present'; exit 1; }
grep -qF 'function pads(){' index.html && { echo 'shape: pads() still present'; exit 1; }
grep -qF 'yk-hdrsync' index.html && { echo 'shape: hdrsync still present'; exit 1; }
grep -qF 'function glow(){' index.html && { echo 'shape: glow still present'; exit 1; }
grep -qF "setProperty('padding-inline'" index.html && { echo 'shape: inline padding writer still present'; exit 1; }
grep -qF 'border-radius:12px!important' yk57.js || { echo 'shape: station button radius missing in yk57'; exit 1; }
grep -qF 'var GRAD=' playback-rows.js && { echo 'shape: per-frame pp writer still present'; exit 1; }
grep -qF 'yk-play' playback-rows.js || { echo 'shape: play state toggle missing'; exit 1; }
node --check yk57.js && node --check playback-rows.js && echo 'shape: js syntax ok'
python3 - <<'PYINL'
import re
t=open('index.html',encoding='utf-8').read()
n=len(re.findall(r'style\.setProperty\([^)]*important',t))
print('shape: remaining inline important writes:',n)
assert n<200,'inline writers not reduced: %d'%n
PYINL

)

# ---- Static shell b632 (header, row, glue, no late writers)
(
set -e
cd src/app/src/main/assets/www
python3 - <<'PYS'
import io,re,os
P="./"
def rd(f): return io.open(P+f,encoding="utf-8").read()
def wr(f,s): io.open(P+f,"w",encoding="utf-8").write(s)

# ---- patch_hdr.py ----



t=rd('index.html')

# ---------- 1. static header ----------
old_hdr=re.search(r'<header>.*?</header>',t,re.S)
assert old_hdr and t.count('<header>')==1, 'header anchor'
new_hdr=('<header><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 18 5 7l5 5 2-7 2 7 5-5 2 11z"/></svg>'
 '<h1>YouSaKinG</h1><small id="ver" dir="ltr" data-nt></small>'
 '<div id="hctl">'
 '<button type="button" id="slp-open" data-nt dir="ltr"><span class="zz-i" aria-hidden="true"></span></button>'
 '<button id="lng" data-nt aria-label="اللغة">EN</button>'
 '</div>'
 '<button id="drv" type="button" aria-label="وضع القيادة" title="وضع القيادة"><span class="drv-i" aria-hidden="true"></span></button>'
 '</header>')
t=t[:old_hdr.start()]+new_hdr+t[old_hdr.end():]

# ---------- 2. version text written during parse, right after the header ----------
m=re.search(r"  try\{const v=window\.YK[^\n]*\}catch\(_\)\{\}\n",t)
assert m, 'ver writer anchor'
ver_src=m.group(0)
print('--- original ver writer ---')
print(ver_src[:600])
t=t[:m.start()]+t[m.end():]

# ---------- 3. radio init: header controls already exist ----------
pat=re.compile(r"const hb=document\.createElement\('button'\);hb\.type='button';hb\.id='slp-open';hb\.setAttribute\('data-nt',''\);\nconst lngb=\$\('lng'\);hb\.setAttribute\('dir','ltr'\);const hg=document\.createElement\('div'\);hg\.id='hctl';lngb\.parentNode\.insertBefore\(hg,lngb\);hg\.appendChild\(hb\);hg\.appendChild\(lngb\);lngb\.style\.marginInlineStart='0';\n")
assert len(pat.findall(t))==1, 'radio init anchor %d'%len(pat.findall(t))
t=pat.sub("const hb=$('slp-open'),lngb=$('lng');\n",t)
wr('index.html',t)

y=rd('yk57.js')
pat2=re.compile(r"const hdr=document\.querySelector\('header'\);\nconst btn=document\.createElement\('button'\);btn\.id='drv';btn\.type='button';\nbtn\.innerHTML='<span class=\"drv-i\" aria-hidden=\"true\"></span>';btn\.setAttribute\('aria-label',T\('وضع القيادة','Drive mode'\)\);btn\.setAttribute\('title',T\('وضع القيادة','Drive mode'\)\);\nbtn\.onclick=openD;if\(hdr\)hdr\.appendChild\(btn\);")
assert len(pat2.findall(y))==1, 'drv anchor %d'%len(pat2.findall(y))
y=pat2.sub("const btn=document.getElementById('drv');\nbtn.setAttribute('aria-label',T('وضع القيادة','Drive mode'));btn.setAttribute('title',T('وضع القيادة','Drive mode'));\nbtn.onclick=openD;",y)
wr('yk57.js',y)
print('patched header ok')


# ---- patch_ver.py ----


t=rd('index.html')
# show what is left where the writer used to be
i=t.find("try{")
j=t.find("}catch(_){}",i)
print('--- region after removal ---')
print(repr(t[max(0,i-200):j+40]))
# insert the parse-time writer right after </header>
assert t.count('</header>')==1
NEW=('<script>/* the version label is part of the first frame: it is written during parse, right after the header */\n'
 '(function(){try{\n'
 " var v=(typeof YK!=='undefined'&&YK&&typeof YK.appVersion==='function')?YK.appVersion():'';\n"
 " var el=document.getElementById('ver');if(!el)return;\n"
 " if(!v){el.textContent=''}\n"
 " else if(/-test$/i.test(v)){el.style.position='relative';el.innerHTML='<i style=\"position:absolute;bottom:100%;left:0;right:0;text-align:center;font-style:normal;font-size:9px;letter-spacing:.1em;opacity:.75;line-height:1;white-space:nowrap\">test</i>';var b=document.createElement('span');b.textContent='v'+v.replace(/-test$/i,'');el.appendChild(b)}\n"
 " else{el.textContent='v'+v}\n"
 '}catch(_){}})();\n'
 '</script>')
t=t.replace('</header>','</header>\n'+NEW,1)
wr('index.html',t)
print('inserted parse-time version writer')


# ---- patch_hdr2.py ----


t=rd('index.html')
moved=[]
for sid in ['yk-hdrgap','yk-hdrsize']:
    m=re.search(r'<style id="%s">.*?</style>'%sid,t,re.S)
    assert m,'missing '+sid
    moved.append(m.group(0))
    t=t[:m.start()]+t[m.end():]
ins=''.join(moved)
assert t.count('</head>')==1
t=t.replace('</head>',ins+'</head>',1)
wr('index.html',t)
print('moved', [len(x) for x in moved], 'chars into head')


# ---- patch_zz.py ----


y=rd('yk57.js')
i=y.find('header #slp-open .zz-i{')
assert i>0
j=y.find('}',i)
rule=y[i:j+1]
print('rule chars',len(rule),'backslashes',rule.count('\\'))
assert '\\' not in rule
# remove from yk57.js
y2=y[:i]+y[j+1:]
wr('yk57.js',y2)
# put in head, before </head>
t=rd('index.html')
assert t.count('</head>')==1
t=t.replace('</head>','<style id="yk-zz">%s</style></head>'%rule,1)
wr('index.html',t)
print('moved zz-i mask into head; yk57 -%d chars'%(len(y)-len(y2)))


# ---- patch_pin.py ----


t=rd('index.html')
pat=re.compile(r"h\.style\.setProperty\('height',HH\+'px','important'\);h\.style\.setProperty\('box-sizing','border-box','important'\);h\.style\.setProperty\('margin-bottom',HM\+'px','important'\);h\.style\.setProperty\('padding-bottom',HP\+'px','important'\)")
assert len(pat.findall(t))==1, 'inline header writes: %d'%len(pat.findall(t))
t=pat.sub("",t)
css='<style id="yk-hdrpin-css">html body header{height:64px!important;box-sizing:border-box!important;margin-bottom:0!important;padding-bottom:0!important}</style>'
assert t.count('</head>')==1
t=t.replace('</head>',css+'</head>',1)
wr('index.html',t)
print('header geometry moved to head; inline writes removed')


# ---- patch_hctl.py ----


y=rd('yk57.js')
START='#hctl{display:contents!important}html header{direction:ltr!important}'
END="html header #lng{order:3;margin-inline-start:0!important}"
i=y.find(START); assert i>0
j=y.find(END,i); assert j>0
j+=len(END)
rule=y[i:j]
assert '\\' not in rule
y2=y[:i]+y[j:]
wr('yk57.js',y2)
t=rd('index.html')
assert t.count('</head>')==1
t=t.replace('</head>','<style id="yk-hctl-css">%s</style></head>'%rule,1)
wr('index.html',t)
print('moved %d chars: %s'%(len(rule),rule[:120]))


# ---- patch_drv.py ----


y=rd('yk57.js')
rules=[]
for sel in ['header #drv .drv-i{','#onbt .op-i{']:
    i=y.find(sel)
    assert i>0, sel
    j=y.find('}',i)
    rule=y[i:j+1]
    assert '\\' not in rule and "'" not in rule
    rules.append(rule)
    y=y[:i]+y[j+1:]
wr('yk57.js',y)
t=rd('index.html')
assert t.count('</head>')==1
t=t.replace('</head>','<style id="yk-masks">%s</style></head>'%''.join(rules),1)
wr('index.html',t)
print('moved drv/onbt masks:',[len(r) for r in rules])


# ---- patch_ab.py ----


t=rd('index.html')

m1=re.search(r'<div class="row"><button id="favb">.*?</div>',t,re.S)
m2=re.search(r'<div class="row" style="margin-top:10px;align-items:center"><button id="abA">.*?</div>',t,re.S)
assert m1 and m2, 'row anchors'
row1=m1.group(0); row2=m2.group(0)
inner2=re.search(r'>(<button id="abA">.*)</div>$',row2,re.S).group(1)
print('row1:',row1[:120])
print('moved:',inner2[:160])
new_row1=row1[:-len('</div>')]+inner2+'</div>'
t=t[:m1.start()]+new_row1+t[m1.end():]
# delete the now empty second row
t=t.replace(row2+'\n','',1)
assert 'id="abA"' in t and t.count('id="abA"')==1
wr('index.html',t)

y=rd('yk57.js')
pat=re.compile(r"function mv\(\)\{[^\n]*\n\}\nmv\(\);setTimeout\(mv,500\);setTimeout\(mv,2000\);")
assert len(pat.findall(y))==1, 'mv anchor %d'%len(pat.findall(y))
y=pat.sub("",y)
wr('yk57.js',y)
print('mv() and both timeouts removed')


# ---- patch_rowcss.py ----


merged='#favb,#shuf,#rep,#spd{font-size:0!important;line-height:0;width:56px;min-width:56px;height:44px;padding:0!important;display:inline-flex!important;align-items:center;justify-content:center;gap:2px;position:relative;flex:0 0 56px}#favb::before,#shuf::before,#rep::before,#spd::before{content:"";width:22px;height:22px;background:currentColor;-webkit-mask:var(--ico) center/contain no-repeat;mask:var(--ico) center/contain no-repeat}#favb{--ico:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22%23000%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M12%2020.5s-7.5-4.6-9.2-9.3C1.6%208%203.5%204.8%206.8%204.8c2%200%203.5%201.1%205.2%203%201.7-1.9%203.2-3%205.2-3%203.3%200%205.2%203.2%204%206.4-1.7%204.7-9.2%209.3-9.2%209.3z%22%2F%3E%3C%2Fsvg%3E")}#favb[data-f="1"]{--ico:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22%23000%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20fill%3D%22%23000%22%20d%3D%22M12%2020.5s-7.5-4.6-9.2-9.3C1.6%208%203.5%204.8%206.8%204.8c2%200%203.5%201.1%205.2%203%201.7-1.9%203.2-3%205.2-3%203.3%200%205.2%203.2%204%206.4-1.7%204.7-9.2%209.3-9.2%209.3z%22%2F%3E%3C%2Fsvg%3E")}#shuf{--ico:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22%23000%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M3%206h3.5c5%200%206%2012%2011%2012H21M3%2018h3.5c1.8%200%203-1.6%204.1-3.4M14%208.6C15%207.2%2016.2%206%2017.5%206H21%22%2F%3E%3Cpath%20d%3D%22M18%203l3%203-3%203M18%2015l3%203-3%203%22%2F%3E%3C%2Fsvg%3E")}#rep{--ico:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22%23000%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M17%202l4%204-4%204%22%2F%3E%3Cpath%20d%3D%22M3%2011V9a3%203%200%20013-3h15%22%2F%3E%3Cpath%20d%3D%22M7%2022l-4-4%204-4%22%2F%3E%3Cpath%20d%3D%22M21%2013v2a3%203%200%2001-3%203H3%22%2F%3E%3C%2Fsvg%3E")}#spd{--ico:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2024%2024%22%20fill%3D%22none%22%20stroke%3D%22%23000%22%20stroke-width%3D%222%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22%3E%3Cpath%20d%3D%22M4.5%2018a9%209%200%201115%200%22%2F%3E%3Cpath%20d%3D%22M12%2014l4-5%22%2F%3E%3C%2Fsvg%3E");width:76px;min-width:76px;flex-basis:76px}#spd::after{content:attr(data-sp);font-size:13px;font-weight:800;line-height:1;margin-inline-start:4px;direction:ltr}#rep[data-r="song"]::after{content:"1";position:absolute;font-size:10px;font-weight:900;line-height:1;left:50%;top:50%;transform:translate(-50%,-52%);color:inherit;margin:0}#rep[data-r="song"]::before{width:26px;height:26px}#favb,#shuf,#rep,#spd{margin:0}.row:has(>#favb){display:flex!important;flex-wrap:nowrap;gap:12px;justify-content:center}#atb{display:none!important}.row:has(>#favb){gap:4px!important;justify-content:flex-start!important;align-items:center;flex-wrap:nowrap!important}#favb,#shuf,#rep{width:34px!important;min-width:34px!important;flex:0 0 34px!important;height:34px!important;min-height:34px!important;border-radius:10px}#spd{width:50px!important;min-width:50px!important;flex:0 0 50px!important;height:34px!important;min-height:34px!important;border-radius:10px}#favb::before,#shuf::before,#rep::before,#spd::before{width:18px!important;height:18px!important}#rep[data-r="song"]::before{width:20px!important;height:20px!important}#rep[data-r="song"]::after{font-size:8px!important}#spd::after{font-size:11px!important;margin-inline-start:2px!important}.row:has(>#favb)>#abA,.row:has(>#favb)>#abB,.row:has(>#favb)>#abX{flex:0 0 auto!important;width:auto!important;min-width:0!important;height:34px!important;min-height:34px!important;padding:0 7px!important;font-size:12px!important;border-radius:10px}.row:has(>#favb)>#abt{flex:1 1 0!important;min-width:0;font-size:10px!important;line-height:1.15;margin-inline-start:4px!important;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.row:has(>#abA):not(:has(>#favb)){display:none!important}#favb,#shuf,#rep{width:30px!important;min-width:30px!important;flex:0 0 30px!important;height:32px!important;min-height:32px!important}#spd{width:46px!important;min-width:46px!important;flex:0 0 46px!important;height:32px!important;min-height:32px!important}#favb::before,#shuf::before,#rep::before,#spd::before{width:17px!important;height:17px!important}.row:has(>#favb){gap:3px!important}.row:has(>#favb)>#abA,.row:has(>#favb)>#abB,.row:has(>#favb)>#abX{width:28px!important;min-width:28px!important;flex:0 0 28px!important;height:32px!important;min-height:32px!important;padding:0!important;font-size:0!important;position:relative}.row:has(>#favb)>#abA::before,.row:has(>#favb)>#abB::before,.row:has(>#favb)>#abX::before{font-size:13px;font-weight:800;line-height:1}#abA::before{content:"A"}#abB::before{content:"B"}#abX::before{content:"\\2715"}.row:has(>#favb)>#abt{flex:1 1 0!important;min-width:0;font-size:10px!important;line-height:1.1;white-space:normal!important;overflow:hidden;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;margin-inline-start:3px!important;text-align:start}'
y=rd('yk57.js')
for sid in ['yk-picons','yk-pcompact','yk-pcompact2']:
    pat=re.compile(r"const s=document\.createElement\('style'\);s\.id='%s';\ns\.textContent=.*?;\ndocument\.head\.appendChild\(s\);"%sid,re.S)
    n=len(pat.findall(y))
    assert n==1,'%s blocks %d'%(sid,n)
    y=pat.sub('',y)
wr('yk57.js',y)
t=rd('index.html')
assert t.count('</head>')==1
t=t.replace('</head>','<style id="yk-pics">%s</style></head>'%merged,1)
wr('index.html',t)
print('merged css chars',len(merged),'-> head; yk57 now',len(y))


# ---- patch_main.py ----


t=rd('index.html')
base='main{max-width:560px;margin:0 auto;padding:12px 16px 96px}'
assert t.count(base)==1
t=t.replace(base,'main{max-width:560px;margin:0 auto;padding:12px 10px 96px}',1)
late='main{padding-inline:10px}'
assert t.count(late)==1
t=t.replace(late,'',1)
wr('index.html',t)
print('main padding: single owner, 10px inline from the head')


# ---- patch_glue.py ----


t=rd('index.html')

# 1. no transition on the first application
old_tr="var ms=(el===qEl())?MSQ:MS;\n  var tr=dragging?'none':('top '+ms+'ms ease');"
assert t.count(old_tr)==1, 'tr anchor'
new_tr="var ms=(el===qEl())?MSQ:MS;\n  var tr=(first||dragging)?'none':('top '+ms+'ms ease');"
t=t.replace(old_tr,new_tr,1)

# declare `first` and clear it after the initial attach
old_glue=" function glue(el){"
assert t.count(old_glue)==1
t=t.replace(old_glue," var first=true;\n function glue(el){",1)

old_attach=" setInterval(attach,200);attach();"
assert t.count(old_attach)==1, 'attach anchor'
t=t.replace(old_attach," attach();first=false;",1)

# 3. drop the self-observing style MutationObserver
old_watch=" function watch(el){if(!el||el.__ykW)return;el.__ykW=1;new MutationObserver(function(){glue(el)}).observe(el,{attributes:true,attributeFilter:['style']});glue(el)}"
assert t.count(old_watch)==1, 'watch anchor'
t=t.replace(old_watch," function watch(el){if(!el||el.__ykW)return;el.__ykW=1;glue(el)}",1)

# 2. static properties into head CSS, out of glue()
old_want="  var want=[['bottom',nh+'px'],['height','auto'],['max-height','none'],['margin-bottom','0px']];\n  for(var i=0;i<want.length;i++){\n   var k=want[i][0],v=want[i][1];\n   if(el.style.getPropertyValue(k)!==v||el.style.getPropertyPriority(k)!=='important'){el.style.setProperty(k,v,'important')}\n  }"
assert t.count(old_want)==1, 'want anchor'
t=t.replace(old_want,"  var v='--yk-nh',cur=el.style.getPropertyValue(v);if(cur!==nh+'px')el.style.setProperty(v,nh+'px')",1)

css=('<style id="yk-glue-css">'
     'html body #t-play>.card:nth-child(2){bottom:var(--yk-nh,57px)!important;height:auto!important;max-height:none!important;margin-bottom:0!important}'
     'html body #yk-rescard{bottom:var(--yk-nh,57px)!important;height:auto!important;max-height:none!important;margin-bottom:0!important}'
     '</style>')
assert t.count('</head>')==1
t=t.replace('</head>',css+'</head>',1)
wr('index.html',t)
print('glue: first-application transition off, static props in head, self-observer + 200ms interval removed')

# ---- f(): write top only when the value changes ----
f_old='function f(){var b=k.getBoundingClientRect().bottom,e=document.getElementById("yk-sel"),t=b;if(e){var s2=e.getBoundingClientRect().bottom+6;if(s2>t)t=s2}h.style.setProperty("top",t+"px","important")}'
f_new='var ykTopW="";function f(){var b=k.getBoundingClientRect().bottom,e=document.getElementById("yk-sel"),t=b;if(e){var s2=e.getBoundingClientRect().bottom+6;if(s2>t)t=s2}var w=t+"px";if(w===ykTopW)return;ykTopW=w;h.style.setProperty("top",w,"important")}'
_t=rd('index.html')
assert _t.count(f_old)==1, 'f anchor %d'%_t.count(f_old)
wr('index.html',_t.replace(f_old,f_new,1))
print('f(): writes only on change')
PYS
grep -qF 'id="hctl"' index.html || { echo "b632: header not static"; exit 1; }
grep -qF 'id="yk-pics"' index.html || { echo "b632: row css missing"; exit 1; }
grep -qF 'var ykTopW' index.html || { echo "b632: f() guard missing"; exit 1; }
grep -qF 'id="yk-glue-css"' index.html || { echo "b632: glue css missing"; exit 1; }
node --check yk57.js && node --check playback-rows.js && echo "b632: js ok"

)

# ---- Static shell b632 (#vz single owner)
(
set -e
cd src/app/src/main/assets/www
python3 - <<'PYS'
import io
p='index.html'
t=io.open(p,encoding='utf-8').read()
old_a='#vz{width:100%;height:56px;display:block;margin-top:12px}'
new_a='#vz{width:100%;height:14px;display:block;margin-top:4px}'
old_b='<style id="yk-pcfix">#t-play>.card #vz{height:14px!important;margin-top:4px!important}</style>'
assert t.count(old_a)==1, t.count(old_a)
t=t.replace(old_a,new_a,1)
assert t.count(old_b)==1, t.count(old_b)
t=t.replace(old_b,'',1)
io.open(p,'w',encoding='utf-8').write(t)
assert new_a in t and old_a not in t and old_b not in t
print('b632 #vz single owner ok')
p2='yk57.js'
y=io.open(p2,encoding='utf-8').read()
oy='html[data-ykvz="4"] #vz{display:block!important;height:26px!important;margin-top:6px}'
ny='html[data-ykvz="4"] #vz{display:block!important}'
assert y.count(oy)==1, y.count(oy)
y=y.replace(oy,ny,1)
io.open(p2,'w',encoding='utf-8').write(y)
print('vz size owner: head rule only')
PYS

)
