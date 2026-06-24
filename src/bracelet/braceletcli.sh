#!/bin/bash

### Name: braceletcli
### Description: Yes I wrote all of this in bash :sob:
### Created: November 26th, 2026 (Wow 11/26/26)
### Author: LeAndre C.

function usage() {
printf "\nBracelet CLI (%s)\n
	-h, --help - Returns this usage prompt.
	-e, --endpoint - Returns the current saved endpoint.
	-f, --fetch <UserID> [debug] - Returns the Raw JSON response from the Bracelet API.
	-v, --version [-u] - Returns the version of bracelet.py you're on.
	\n" "$(version)"
}

### The old usage function that doesn't support the "REPLY" variable.
###function usage() {
###	echo """
###	Bracelet CLI ($(version)) \n
###
###	-h, --help - Returns this usage prompt.
###	-e, --endpoint - Returns the current saved endpoint.
###	-f, --fetch <UserID> [debug] - Returns the Raw JSON response from the Bracelet API.
###	-v, --version [u] - Returns the version of bracelet.py you're on
###	"""
###}

function version() {
if [[ $2 == "-u" || $2 == "--usage" || ! $1 ]]; then {
	python3 -c "from bracelet import __version__; print(__version__)"
	return
}
fi
python3 -c "
try:
    import bracelet
    print('Bracelet Version:', bracelet.__version__)
except Exception as e:
    print('Failed to get version:', e)
"
}

function endpoint() {
if [[ ! $1 == "" ]]; then {
	echo "W.I.P"
	return
}
fi
python3 -c "
try:
    import bracelet
    print('Bracelet Endpoint:', bracelet.__endpoint__)
except Exception as e:
    print('Failed to get endpoint:', e)
"
}

function fetch() {
        if [[ $2 == "True" || $2 == "true" || $2 == "T" || $2 == "t" || $2 == "Y" || $2 == "y" ]]; then {
		Debug="True"
	} else {
		Debug="False"
	}
	fi
python3 -c """
try:
    from bracelet import Bracelet
    print(Bracelet(debug=$Debug, endpoint='https://api.bracelet.oriaxen.com').fetch_data('$1'))
except Exception as e:
    print('Failed to fetch BraceletData for', '$1', e)
"""
}

function main() {
	local REPLY
	if [[ $1 == "-v" || $1 == "--version" ]]; then {
		REPLY=$(version "$1" "$2")
	} elif [[ $1 == "-h" || $1 == "--help" ]]; then {
		REPLY=$(usage)
	} elif [[ $1 == "-e" || $1 == "--endpoint" ]]; then {
		REPLY=$(endpoint "$2")
	} elif [[ $1 == "-f" && $2 || $1 == "--fetch" && $2 ]]; then {
		REPLY=$(fetch "$2" "$3")
	} else {
		REPLY=$(usage)
	}
	fi
	echo "$REPLY"
}

main "$@"
