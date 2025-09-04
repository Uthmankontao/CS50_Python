import cowsay
import sys

if len(sys.argv) < 2:
    sys.exit("Too few argument")

cowsay.trex("Hello my name is, " + sys.argv[1])