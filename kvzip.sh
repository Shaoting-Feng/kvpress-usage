#!/bin/bash
set -e

python3 run_jsonl_with_kvzip.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/4K/cwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/4K/cwe/output_kvzip.jsonl  --device 1

python3 run_jsonl_with_kvzip.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/8K/cwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/8K/cwe/output_kvzip.jsonl  --device 1

python3 run_jsonl_with_kvzip.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/16K/cwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/16K/cwe/output_kvzip.jsonl  --device 1

python3 run_jsonl_with_kvzip.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/32K/cwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/32K/cwe/output_kvzip.jsonl  --device 1

python3 run_jsonl_with_kvzip.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/64K/cwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/64K/cwe/output_kvzip.jsonl  --device 1

python3 run_jsonl_with_kvzip.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/4K/fwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/4K/fwe/output_kvzip.jsonl  --device 1

python3 run_jsonl_with_kvzip.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/8K/fwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/8K/fwe/output_kvzip.jsonl  --device 1

python3 run_jsonl_with_kvzip.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/16K/fwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/16K/fwe/output_kvzip.jsonl  --device 1

python3 run_jsonl_with_kvzip.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/32K/fwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/32K/fwe/output_kvzip.jsonl  --device 1

python3 run_jsonl_with_kvzip.py --input-jsonl /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/64K/fwe/validation.jsonl   --output-csv /home/ubuntu/shaotingf/cacheserve/RULER/scripts/mydata/64K/fwe/output_kvzip.jsonl  --device 1
