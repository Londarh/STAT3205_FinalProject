import os
import re
from urllib.request import urlopen, urlretrieve

url = "https://www.ncei.noaa.gov/pub/data/swdi/stormevents/csvfiles/"
os.makedirs("data/raw", exist_ok=True)

if os.path.exists("data_files.csv"):
    with open("data_files.csv") as versions:
        files = versions.read().splitlines()[1:]
else:
    with urlopen(url) as response:
        page = response.read().decode()

    files = []
    for year in range(2020, 2025):
        for type in ("details", "fatalities", "locations"):
            pattern = rf"StormEvents_{type}-ftp_v1\.0_d{year}_c\d+\.csv.gz"
            files.append(max(re.findall(pattern, page)))

for file in files:
    urlretrieve(url + file, "data/raw/" + file)
    print("Downloaded: ", file)

with open("data_files.csv", "w") as versions:
    versions.write("filename\n")
    versions.write("\n".join(files) + "\n")
