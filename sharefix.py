#!/usr/bin/env python3
# Adds a native share entry point to the existing JS bridge (exposed to the page as window.YK).
import io, sys, os

root = sys.argv[1] if len(sys.argv) > 1 else 'src'
p = os.path.join(root, 'app/src/main/java/com/YouSaKinG/app/MainActivity.java')
t = io.open(p, encoding='utf-8').read()

if 'public void share(final String t)' in t:
    print('sharefix already applied')
    sys.exit(0)

anchor = """        @JavascriptInterface
        public void batOpen() {"""
add = """        @JavascriptInterface
        public void share(final String t) {
            if (t == null) return;
            runOnUiThread(() -> {
                try {
                    android.content.Intent i = new android.content.Intent(android.content.Intent.ACTION_SEND);
                    i.setType("text/plain");
                    i.putExtra(android.content.Intent.EXTRA_TEXT, t);
                    startActivity(android.content.Intent.createChooser(i, "\u0645\u0634\u0627\u0631\u0643\u0629"));
                } catch (Throwable th) { }
            });
        }

"""
assert anchor in t, 'batOpen anchor not found'
t = t.replace(anchor, add + anchor, 1)
io.open(p, 'w', encoding='utf-8').write(t)
print('sharefix applied')
