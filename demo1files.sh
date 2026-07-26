#!/bin/dash
# create 20 random files. 
 
i=0
while [ $i -lt 20 ]; do
    echo "I'm an empty file" > "$i.txt"
    i=$((i + 1))
done