#!/bin/bash

cd ../ChampSim || exit 1
./config.sh champsim_config.json
make -j $(nproc)

cp bin/champsim ../sber_task_modeling/$1
