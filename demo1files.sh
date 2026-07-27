#!/bin/dash
# create 5 empty files. 
 
i=0
while [ $i -lt 5 ]; do
    echo "I'm an empty file" > "$i.txt"
    i=$((i + 1))
done