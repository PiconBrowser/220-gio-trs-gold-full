#!/usr/bin/env python3
# Merges the pngs of all zips into one folder. A name found in more than one zip
# is taken from the zip with the newest file date. Broken zips are skipped.
# Usage: merge-zips.py <zip folder> <output folder>

from os import listdir, makedirs
from os.path import basename, join
from sys import argv
from zipfile import BadZipFile, ZipFile


def main(zipDir, outDir):
	newest = {}  # name -> (date, zip, entry)
	zips = sorted(x for x in listdir(zipDir) if x.lower().endswith(".zip"))
	for zipName in zips[:]:
		try:
			zipFile = ZipFile(join(zipDir, zipName))
		except BadZipFile:
			print(f"::warning::Skipping broken zip {zipName}")
			zips.remove(zipName)
			continue
		with zipFile:
			for info in zipFile.infolist():
				name = basename(info.filename)
				if name.lower().endswith(".png"):
					name = f"{name[:-4]}.png"
					if name not in newest or info.date_time > newest[name][0]:
						newest[name] = (info.date_time, zipName, info.filename)
	makedirs(outDir, exist_ok=True)
	for zipName in zips:
		with ZipFile(join(zipDir, zipName)) as zipFile:
			for name, (date, source, entry) in newest.items():
				if source == zipName:
					with open(join(outDir, name), "wb") as f:
						f.write(zipFile.read(entry))
	print(f"{len(newest)} pngs merged from {len(zips)} zips")
	return 0 if newest else 1


if __name__ == "__main__":
	exit(main(argv[1], argv[2]))
