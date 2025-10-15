#!/bin/bash
set -e

python3 run_jsonl_with_duoattention.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/4K/cwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/4K/cwe/output_duo.jsonl  --device 0 --rate-csv /home/ubuntu/shaotingf/cacheserve/kvpress_usage/duo_cwe_4K.csv

python3 run_jsonl_with_duoattention.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/8K/cwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/8K/cwe/output_duo.jsonl  --device 0 --rate-csv /home/ubuntu/shaotingf/cacheserve/kvpress_usage/duo_cwe_8K.csv

python3 run_jsonl_with_duoattention.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/16K/cwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/16K/cwe/output_duo.jsonl  --device 0 --rate-csv /home/ubuntu/shaotingf/cacheserve/kvpress_usage/duo_cwe_16K.csv

python3 run_jsonl_with_duoattention.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/32K/cwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/32K/cwe/output_duo.jsonl  --device 0 --rate-csv /home/ubuntu/shaotingf/cacheserve/kvpress_usage/duo_cwe_32K.csv

python3 run_jsonl_with_duoattention.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/64K/cwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/64K/cwe/output_duo.jsonl  --device 0 --rate-csv /home/ubuntu/shaotingf/cacheserve/kvpress_usage/duo_cwe_64K.csv

python3 run_jsonl_with_duoattention.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/4K/fwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/4K/fwe/output_duo.jsonl  --device 0 --rate-csv /home/ubuntu/shaotingf/cacheserve/kvpress_usage/duo_fwe_4K.csv

python3 run_jsonl_with_duoattention.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/8K/fwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/8K/fwe/output_duo.jsonl  --device 0 --rate-csv /home/ubuntu/shaotingf/cacheserve/kvpress_usage/duo_fwe_8K.csv

python3 run_jsonl_with_duoattention.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/16K/fwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/16K/fwe/output_duo.jsonl  --device 0 --rate-csv /home/ubuntu/shaotingf/cacheserve/kvpress_usage/duo_fwe_16K.csv

python3 run_jsonl_with_duoattention.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/32K/fwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/32K/fwe/output_duo.jsonl  --device 0 --rate-csv /home/ubuntu/shaotingf/cacheserve/kvpress_usage/duo_fwe_32K.csv

python3 run_jsonl_with_duoattention.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/64K/fwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/64K/fwe/output_duo.jsonl  --device 0 --rate-csv /home/ubuntu/shaotingf/cacheserve/kvpress_usage/duo_fwe_64K.csv
