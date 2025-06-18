#!/bin/bash

set -eu

echo "~ Installing TMC-CLI ~"
echo "(If your shell is not bash, you may have to do the installation manually.)"
echo ""

echo "Fetching latest version URL from https://download.mooc.fi"
if ! PAGE=$(curl -s https://download.mooc.fi); then
  echo "Failed to reach download.mooc.fi" >&2
  exit
fi

# get platform and os, e.g. "x86_64" and "Linux"
platform=${1:-$(uname -m)}
os=${2:-$(uname -s)}
version=${3:-""}

if [[ "$os" == "Darwin" ]] || [[ "$os" == "mac" ]]; then
  file_prefix="tmc-cli-rust-${platform}-apple-darwin-v"
else
  file_prefix="tmc-cli-rust-${platform}-unknown-linux-gnu-v"
fi

regex="^tmc-cli-rust/${file_prefix}([0-9]+\.[0-9]+\.[0-9]+)$"

if [ "$version" = "" ];
then
  # Finding the latest version of the executable
  version="0.0.0"
  # splits using < and >, hacky but gets the job done...
  IFS="<>"
  read -r -a entries <<< "$PAGE"
  for entry in "${entries[@]}"; do
    if [[ ${entry} =~ $regex ]]; then
      new_version="${BASH_REMATCH[1]}"

      IFS=.
      read -r -a old <<< "$version"
      read -r -a new <<< "$new_version"

      if (( "${new[0]}" > "${old[0]}" )); then
        version=$new_version
      elif (( "${new[0]}" >= "${old[0]}" )) && (( "${new[1]}" > "${old[1]}" )) ; then
        version=$new_version
      elif (( "${new[0]}" >= "${old[0]}" )) && (( "${new[1]}" >= "${old[1]}" )) && (( "${new[2]}" > "${old[2]}" )) ; then
        version=$new_version
      fi
    fi
  done

  if [[ $version == "0.0.0" ]]; then
    echo "Could not find version";
    exit 1
  fi
  echo "Latest version: $version"
fi

filename="${file_prefix}${version}"
URL="https://download.mooc.fi/tmc-cli-rust/$filename"

echo ""
echo "Downloading TMC-CLI from the following address"
echo "$URL"
echo

curl -L "$URL" > "$PWD/tmc"

if [ ! -f "$PWD/tmc" ]; then
  echo "Error downloading TMC-CLI"
  exit 1
fi

# Gives execution privileges for the file
chmod u+x "$PWD/tmc"