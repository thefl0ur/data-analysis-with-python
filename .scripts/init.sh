#!/bin/bash

set -e
if [ ! -f $HOME/.config/tmc-tmc_cli_rust/credentials.json ]; then
    mkdir -p $HOME/.config/tmc-tmc_cli_rust/
    ln -s /mnt/credentials.json $HOME/.config/tmc-tmc_cli_rust/credentials.json
fi;

