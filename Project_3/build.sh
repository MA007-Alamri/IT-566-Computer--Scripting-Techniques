#!/bin/bash

# Global Constants
declare -r SRC_DIR="src"
declare -r TESTS_DIR="tests"
declare -r DOCS_DIR="docs"

# Required development tools
declare -r TOOLS="git python pipenv"

check_tools() {

    for tool in $TOOLS
    do
        if command -v "$tool" &> /dev/null; then
            echo "$tool: OK"
        else
            echo "$tool: MISSING"
            exit 1
        fi
    done
}