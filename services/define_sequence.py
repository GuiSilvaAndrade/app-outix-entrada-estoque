from xml.dom import minidom
import os

def define_sequence() -> list:
    """ Create an nfe list and a purchase day list and reorganize both """

    nfe_list = os.listdir('data/input')
    days = []


    # Stores the day of each NF-e
    for nfe in nfe_list:
        xml = minidom.parse(open(f'data/input/{nfe}'))

        date = xml.getElementsByTagName('dhEmi')[0].firstChild.data
        day = int(date[8:10])
        days.append(day)   

    # Just trust
    for _ in range(len(days)-1):
        for i in range(len(days)-1):
            d1 = days[i]
            d2 = days[i+1]
            s1 = nfe_list[i]
            s2 = nfe_list[i+1]

            if (d1 > d2):
                days[i] = d2
                days[i+1] = d1
                nfe_list[i] = s2
                nfe_list[i+1] = s1

    return nfe_list
 
