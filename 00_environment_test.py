import sys
import platform

print("Python Environment Verification")
print("--------------------------------")
print("Python Version:", sys.version)
print("Interpreter:", sys.executable)
print("Operating System:", platform.system())
print("Architecture:", platform.machine())
print("Python is working successfully!")