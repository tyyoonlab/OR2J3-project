#!/bin/sh

for d in ./*/*/*.result.zip; do
  unzip -u $d -d "${d%.result.zip}"
done

for d in ./*/*/*.result/; do
  mv "$d" "${d%.result/}"
done

for d in ./*/*/*.result.zip; do
  rm $d 
done

