#!/bin/bash

cd ~/CLP-project/data || exit 1

echo "Downloading latest PhishTank feed..."

wget \
    -O online-valid-new.csv \
    http://data.phishtank.com/data/online-valid.csv

if [ $? -eq 0 ]; then

    mv \
        online-valid-new.csv \
        online-valid.csv

    echo "PhishTank feed updated successfully."

else

    echo "PhishTank feed update failed."

    rm -f online-valid-new.csv

fi
