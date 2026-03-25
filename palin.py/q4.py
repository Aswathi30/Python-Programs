import re
import fileinput
import subprocess
from collections import Counter
cnt = Counter()
ipre = re.compile(r'^(?P<ip>(([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])\.){3}([0-9]|[1-9][0-9]|1[0-9]{2}|2[0-4][0-9]|25[0-5])) - -')
filepath = 'cc_logs'
mylist = []
with open(filepath) as fp:
    for line in fp:
        m = ipre.match(line)
        if m is not None:

             ip = m.groupdict()['ip']
             mylist.append(str(ip))
            #print(ip)
        cnt[ip] += 1
uniq_ip = list(set(mylist))
print(uniq_ip)
print("unixue ip count in log is ", len(uniq_ip) , ".")