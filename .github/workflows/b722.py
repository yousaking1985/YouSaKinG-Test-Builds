#!/usr/bin/env python3
# b722: run the four part-patches in order against the www directory.
import os
import subprocess
import sys

here = os.path.dirname(os.path.abspath(__file__))
target = sys.argv[1]
for part in ('a', 'b', 'c', 'd'):
    script = os.path.join(here, 'b722%s.py' % part)
    print('--- running %s' % script)
    subprocess.check_call([sys.executable, script, target])
print('b722: all four parts applied')
