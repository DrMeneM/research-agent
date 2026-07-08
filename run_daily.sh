#!/bin/bash

cd /import/homes/meneghin/Desktop/PostDoc_Material/research-agent

source /import/homes/meneghin/miniconda3/bin/activate research-agent

python run.py >> logs/research_agent.log 2>&1