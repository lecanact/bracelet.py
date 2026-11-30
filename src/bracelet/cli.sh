#!/bin/bash

### bracelet.py CLI
### Yes I wrote all of this in bash :sob:
### Created: November 26th, 2026 (Wow 11/26/26)
### Author: LeAndre C.

function help-cmd() {
	echo """
	bracelet.py CLI

	-h, --help - Returns this help prompt.
	-e, --endpoint - Returns the current saved endpoint.
	-f, --fetch <UserID> [debug (True/False)] - Returns the Raw JSON response from the Bracelet API.
	-v, --version - Returns the version of bracelet.py you're on
	"""
}

function version-cmd() {
python3 -c """
try:
    import bracelet
    print('Bracelet Version:', bracelet.__version__)
except Exception as e:
    print('Failed to get version:', e)
    pass
"""
}

function endpoint-cmd() {
python3 -c """
try:
    import bracelet
    print('Bracelet Endpoint:', bracelet.__endpoint__)
except Exception as e:
    print('Failed to get endpoint:', e)
    pass
"""
}

function fetch-cmd() {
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
    print('Failed to fetch BraceletData for', '$UserID', e)
    pass
"""
}

function main() {
	local arg1=$1

	if [[ $arg1 == "-v" || $arg1 == "--version" ]]; then {
		version-cmd
	} elif [[ $arg1 == "-h" || $arg1 == "--help" ]]; then {
		help-cmd
	} elif [[ $arg1 == "-e" || $arg1 == "--endpoint" ]]; then {
		endpoint-cmd
	} elif [[ $arg1 == "-f" && $2 || $arg1 == "--fetch" && $2 ]]; then {
		fetch-cmd $2 $3
	} else {
		help-cmd
	}
	fi
}

main "$@"
