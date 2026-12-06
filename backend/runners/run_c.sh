#!/bin/sh
set -e
gcc -o /workspace/out /workspace/code.c -lm
exec /workspace/out
