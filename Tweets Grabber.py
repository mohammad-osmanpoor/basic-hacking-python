'''
Caution
--------
Using this script for any malicious purpose is prohibited and against the law. Please read Twitter terms and conditions carefully. 
Use it on your own risk. 
'''

# Tweets Grabber


from BeautifulSoup import BeautifulSoup as soupy
import urllib
import re


html = urllib.urlopen('https://twitter.com/mohammad').read()
soup = soupy(html)
#Navigate to my twitter home page mhammad, store the HTML page into html variable and pass it
#to soupy function so we can parse it


x = soup.find("meta", {"name":"description"})['content']
#Here we search for specific HTML meta tags


filter = re.findall(r'"(.*?)"',x)  # After parsing the html page, our tweet is located between double quotations
tweet =  filter[0]                 # using regular expression we filter out the tweet  
print tweet



