#!/bin/bash

# Global Constants
declare -r SRC_DIR="src"
declare -r TESTS_DIR="tests"
declare -r DOCS_DIR="docs"

# Required development tools
    if [[ "$OSTYPE" == "msys"* || "$OSTYPE" == "cygwin"* ]]; then
        declare -r PYTHON="python"
    else
        declare -r PYTHON="python3"
    fi

    declare -r TOOLS="git $PYTHON"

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
    $PYTHON -m pipenv --version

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
    $PYTHON -m pipenv run python -m pytest $TESTS_DIR/
}

runmain() {
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        python3 -m pipenv run python3 $SRC_DIR/main.py
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        python3 -m pipenv run python3 $SRC_DIR/main.py
    elif [[ "$OSTYPE" == "msys"* || "$OSTYPE" == "cygwin"* ]]; then
        python -m pipenv run python $SRC_DIR/main.py
    else
        echo "Unsupported operating system"
    fi
}

install() {
    $PYTHON -m pipenv install --dev
    $PYTHON -m pipenv install
}

check_doc_strings() {
    $PYTHON -m pipenv run python -m pydocstyle -v $SRC_DIR/
}

process_arguments() {
    case "$1" in
        --help)
            display_usage
            help
            ;;
        --checktools)
            check_tools
            ;;
        --runtests)
            runtests
            ;;
        --runmain)
            runmain
            ;;
        --install)
            install
            ;;
        --docstrings)
            check_doc_strings
            ;;
        *)
            default_action
            ;;
    esac
}

main() {
    process_arguments "$1"
}

main "$@"