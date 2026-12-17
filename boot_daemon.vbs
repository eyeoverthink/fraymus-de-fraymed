Set sh = CreateObject("WScript.Shell")
sh.Environment("PROCESS")("GIT_EXE") = "C:\Program Files\Git\cmd\git.exe"
sh.Environment("PROCESS")("PY_EXE") = "C:\Users\eyeka\AppData\Local\Python\pythoncore-3.14-64\python.exe"
sh.Environment("PROCESS")("DREAMER_MODEL") = "fraynix-dreamer-ultimate:120b"
sh.Environment("PROCESS")("TRYME_LOOP_MODEL") = "fraynix-dreamer-ultimate:8b"
' Set GEMINI_API_KEY / FRAYMUS_TOKEN in the process environment before launch — do not commit secrets.
sh.Environment("PROCESS")("GEMINI_API_KEY") = ""
sh.Environment("PROCESS")("FRAYMUS_URL") = "http://127.0.0.1:8000"
sh.Environment("PROCESS")("FRAYMUS_TOKEN") = ""
sh.Run """C:\Program Files\Eclipse Adoptium\jdk-25.0.1.8-hotspot\bin\java.exe"" -cp ""F:\FRAYNIX-DREAMER-120B\src"" FraymusDreamer120BDaemon ""F:\FRAYNIX-DREAMER-120B""", 0, False
