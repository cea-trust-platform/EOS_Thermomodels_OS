#!/bin/bash

export PYTHONPATH=@COOLPROP_PYLIB@:$PYTHONPATH

python3 auto_generate_coolprop_index.py
