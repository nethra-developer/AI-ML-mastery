import argparse
parser = argparse.ArgumentParser(description="Cheers for Nethra")
parser.add_argument("-n", default=1, type=int, help="number of times to cheer")
args = parser.parse_args()

for x in range(args.n) :
    print("Go Nethra!!!!!!!!!!!!")