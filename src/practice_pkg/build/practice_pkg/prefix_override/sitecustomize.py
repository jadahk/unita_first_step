import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/jadahk/unita_first_step/src/practice_pkg/install/practice_pkg'
