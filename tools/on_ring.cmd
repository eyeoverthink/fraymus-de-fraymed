@echo off
rem PHASE 7 wake wire: the v13 listener runs this single-token command on every ring (coalesced ~15s).
"C:\Users\eyeka\AppData\Local\Python\pythoncore-3.14-64\python.exe" "F:\FRAYNIX-DREAMER-120B\tools\wake_check.py" >> "C:\Users\eyeka\.fraymus-v13\dreamer\wake_log.txt" 2>&1