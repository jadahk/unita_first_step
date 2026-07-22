import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/jadahk/Desktop/unita_first_step/src/install/practice_pkg'
