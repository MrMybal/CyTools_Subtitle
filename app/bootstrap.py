"""Open the standalone interface, including a restart from CyInstaller."""
import sys

from cyinstaller_bridge import take_relaunch_argument

take_relaunch_argument(sys.argv)
from desktop import main

main()
