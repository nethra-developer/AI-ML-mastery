import sys

if len(sys.argv) < 2 :
    sys.exit("Too few words.")

for name in sys.argv[1: ] :
    print(f"Goodbye, {name}")