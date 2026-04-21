#!/usr/bin/python
 
import sys
import urllib
import gzip
 
packageRanks = {}
popfile = file('by_inst')
for line in popfile:
    if line.startswith('#') or line.startswith('----'):
        continue
    parts = line.split()
    packageRanks[parts[1]] = int(parts[0])
popfile.close()
 
def getRank(packageLine):
    parts = packageLine.split(' - ')
    packageName = parts[0]
    if not packageRanks.has_key(packageName):
        return sys.maxint
    return packageRanks[packageName]
 
inputPackages = sys.stdin.readlines()
 
sortedPackages = sorted(inputPackages, key = getRank)
 
for line in sortedPackages:
    print line,
