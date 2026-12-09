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

display_usage() {
    echo "Available commands:"
    echo "--checktools : Check required tools"
    echo "--help : Show available commands"
    echo "--install : Install packages"
    echo "--runmain : Run application"
    echo "--runtests : Run tests"
    echo "--docstrings : Check docstrings"
}

default_action() {
    check_tools
    display_usage
}

runtests() {
    python -m pipenv run python -m pytest $TESTS_DIR/
}