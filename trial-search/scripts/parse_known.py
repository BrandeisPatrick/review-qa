import xml.etree.ElementTree as ET,json,sys
ns={'a':'http://www.w3.org/2005/Atom'}
r=ET.parse(sys.argv[1]).getroot()
for e in r.findall('a:entry',ns):
    print(e.find('a:id',ns).text, e.find('a:published',ns).text[:10]); print('  T:',' '.join(e.find('a:title',ns).text.split())); print('  A:',' '.join(e.find('a:summary',ns).text.split())); print()
