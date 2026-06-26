import whois
import dns.resolver
import shodan
import requests
import argparse   # Imports the built-in argparse module for handling command-line arguments.

# Create an ArgumentParser object.
# This object is responsible for defining, parsing, and validating
# the command-line arguments provided by the user.
parser = argparse.ArgumentParser(
    description="This program does basic info gathering.", #  # Displayed when the user runs: python3 info_gathering.py --help
    usage="python3 info_gathering.py -d DOMAIN [-s IP]") #  # Shows the correct syntax for running the program.
             # This [-s IP] is optional for shodan use case.

# It tells argparse: -d → Short option, --domain → Long option
# "My program accepts a command-line argument named -d or --domain."
# Example: python3 info_gathering.py -d google.com
parser.add_argument("-d", "--domain", help="Enter domain for footpringting")
# This adds another optional command-line argument.
# Similarly above but for Shodan: python3 info_gathering.py -s 8.8.8.8
parser.add_argument("-s", "--shodan", help="Enter IP for shodan search")

# It reads everything the user typed after the script name and stores the values in an object called args.
# python3 info_gathering.py -d google.com -s 8.8.8.8
# Internally, args will contain something like:
# args.domain = "google.com"
# args.shodan = "8.8.8.8"
args = parser.parse_args()
domain = args.domain # This copies the value of args.domain into a regular variable named domain.
shodan_ip = args.shodan  # Similarly, this copies the Shodan IP argument into a more descriptive variable.

print(f"[+] Domain {domain} and IP {shodan_ip}")