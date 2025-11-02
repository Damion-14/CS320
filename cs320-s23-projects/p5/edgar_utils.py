import netaddr
from bisect import bisect
import pandas as pd

import re

ips = pd.read_csv("ip2location.csv")
def lookup_region(ip):
    global ips
    ip_C = re.sub(r"[a-z]", '0', ip)
    ip_int = int(netaddr.IPAddress(ip_C))
    idx = bisect(ips['high'], ip_int)
    return ips.iloc[idx]['region']
    
class Filing:
    def __init__(self, html):
        self.dates = [x for x in re.findall(r"\d{4}\-\d{2}\-\d{2}", html) if int(x[0:4]) <= 2023 and int(x[0:4]) >= 1900 and \
                                                                         int(x[5:7]) <=12 and int(x[8:10]) > 0]
       
        sic = re.findall(r"SIC=(\d*)", html)
        if sic == []:
            self.sic = None
        else:
            self.sic = int(sic[0])
                
        addys = []
        for addr_html in re.findall(r'<div class="mailer">([\s\S]+?)</div>', html):
            lines = []
            #print(addr_html)
            for line in re.findall(r'<span class="mailerAddress">([\s\S]+?)</span>', addr_html):
                #print(line)
                lines.append(line.strip())
          
            addy = ("\n".join(lines))
            if addy != '':
                addys.append(addy)
        self.addresses = addys
                       
    def state(self):
        for x in self.addresses:
            if re.findall(r"([A-Z]{2}) \d{5}", x):
                
                for state in re.findall(r"([A-Z]{2}) \d{5}", x):
                    if state != 'OX':
                        #print(re.findall(r"([A-Z]{2}) \d{5}", x)[-1])
                        return re.findall(r"([A-Z]{2}) \d{5}", x)[-1]
                
        return None