from request import *
import re
import gzip
from lxml import etree
import io
from db import *
import os

create_database()
create_table()

url = 'https://www.walmart.ca/robots.txt'

# request() already returns string
data = request(url)

sitemap_links = []
all_links = []

def get_product_url(data):
    tree = etree.fromstring(data)
    ns={"ns": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    data = tree.xpath("//ns:loc/text()",namespaces = ns)

    return data

for line in data.splitlines():
    if (
        line.startswith("Sitemap:")
        and "sitemap-product" in line
        and "-en.xml" in line
    ):
        sitemap_url = line.replace("Sitemap: ", "").strip()
        sitemap_links.append(sitemap_url)

for sitemap in sitemap_links:

    # request() returns string
    xml = request(sitemap)

    loc_links = re.findall(r"<loc>(.*?)</loc>", xml)

    all_links.extend(loc_links)

folder_path="C:/Users/manan.prajapati/Desktop/Practice/woolmart"
print("Total gz links:", len(all_links))
count=0
for gz_url in all_links:
    count+=1
    print(count)
    print("Downloading:", gz_url)

    data = gzip_request(gz_url)
    a = io.BytesIO(data)
    b = gzip._GzipReader(a)
    data=b.read()
    file_name = gz_url.split("/")[-1].replace(".xml.gz", ".xml")

    file_path = os.path.join(folder_path, file_name)

    # save xml
    xml_text=data.decode()
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(xml_text)

    links=get_product_url(data)
    insert_product(links)
    print(len(links))
