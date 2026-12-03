# Bitdepth scorecard 2026-12-03

Run `2026-12-03-live`, source `live`, started 2026-12-03T09:09:25Z, finished 2026-12-03T11:09:51Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| akashml/fp4 | fp4 | yes | 97.9 | 144 | 0 | 1.00 | 97.9 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 1 | 618.5 | 0.0042 |
| deepinfra/bf16 | bf16 | yes | 97.9 | 144 | 0 | 1.00 | 100.0 | 100.0 | 70.8 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1340.0 | 0.0046 |
| coreweave/fp4 | fp4 | yes | 97.2 | 144 | 0.00 | 1.00 | 97.9 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1213.5 | 0.0040 |
| amazon-bedrock | unknown | no | 96.5 | 144 | 0 | 1.00 | 97.9 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 778.0 | 0.0179 |
| cerebras/fp16 | fp16 | yes | 96.5 | 144 | 0 | 1.00 | 100.0 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 1 | 317.0 | 0.0374 |
| primeintellect/fp4 | fp4 | yes | 96.5 | 144 | 0 | 1.00 | 97.9 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 593.5 | 0.0350 |
| amazon-bedrock/eu-west-1 | unknown | no | 95.8 | 144 | 0.00 | 1.00 | 97.9 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 814.5 | 0.0179 |
| digitalocean | unknown | no | 95.8 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2007.5 | 0.0081 |
| groq | unknown | yes | 95.8 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 325.0 | 0.0343 |
| near-ai/fp4 | fp4 | yes | 95.8 | 144 | 0.00 | 1.00 | 97.9 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1426.0 | 0.0038 |
| baseten/fp4/us | fp4 | no | 95.1 | 144 | 0 | 1.00 | 95.8 | 95.8 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 3 | 456.0 | 0.0134 |
| nebius/fp4 | fp4 | yes | 95.1 | 144 | 0 | 1.00 | 97.9 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 596.0 | 0.0173 |
| parasail/fp4 | fp4 | yes | 95.1 | 144 | 0 | 1.00 | 97.9 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 738.0 | 0.0145 |
| sambanova | unknown | no | 95.1 | 144 | 0 | 1.00 | 97.9 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 348.0 | 0.0199 |
| baseten/fp4 | fp4 | no | 93.8 | 144 | 0 | 1.00 | 95.8 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 2 | 427.0 | 0.0133 |
| crusoe/bf16 | bf16 | yes | 93.8 | 144 | 0 | 1.00 | 95.8 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 509.5 | 0.0065 |
| google-vertex/global | unknown | yes | 92.4 | 144 | 0 | 1.00 | 91.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 454.0 | 0.0107 |
| mancer/fp8 | fp8 | yes | 92.4 | 144 | 0 | 1.00 | 100.0 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 1 | 747.0 | 0.0103 |
| parasail/fast | fp4 | yes | 92.4 | 144 | 0 | 1.00 | 97.9 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 412.5 | 0.0192 |
| venice/int4 | int4 | no | 86.8 | 144 | 0 | 1.00 | 89.6 | 100.0 | 75.0 | 100.0 | 91.7 | 0.00 | 0 | 5 | 1911.5 | 0.0042 |
| siliconflow/fp8 | fp8 | no | 66.0 | 144 | 0 | 1.00 | 79.2 | 16.7 | 66.7 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1470.5 | 0.0216 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 0.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8/priority | fp8 | yes | 86.5 | 133 | 4.50 | 1.00 | 100.0 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 837.0 | 0.0664 |
| alibaba/fp8 | fp8 | yes | 83.5 | 133 | 3.50 | 1.00 | 100.0 | 100.0 | 62.5 | 100.0 | 95.8 | 0.00 | 0 | 0 | 2340.0 | 0.1279 |
| deepinfra/fp8/flex | fp8 | yes | 82.7 | 133 | 7 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1410.0 | 0.0550 |
| deepinfra/fp8 | fp8 | yes | 82.0 | 133 | 6.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 95.8 | 0.00 | 0 | 0 | 808.5 | 0.0964 |
| alibaba/fp8/us-east-1 | fp8 | yes | 78.2 | 133 | 3 | 1.00 | 100.0 | 100.0 | 62.5 | 100.0 | 95.8 | 0.00 | 0 | 0 | 2322.0 | 0.1367 |
| relace/fp4 | fp4 | no | 75.2 | 133 | 8 | 1.00 | 100.0 | 100.0 | 54.2 | 100.0 | 95.8 | 0.00 | 0 | 0 | 953.0 | 0.0788 |
| venice | unknown | no | 75.2 | 133 | 1 | 1.00 | 100.0 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1086.5 | 0.0684 |
| siliconflow/fp8 | fp8 | no | 65.4 | 133 | 3.00 | 1.00 | 100.0 | 100.0 | 62.5 | 100.0 | 95.8 | 0.00 | 0 | 0 | 2912.0 | 0.0802 |
| azure/us | unknown | no | 57.1 | 133 | 1 | 1.00 | 100.0 | 100.0 | 45.8 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1022.5 | 0.1741 |
| baidu/fp8 | fp8 | no | 45.1 | 102 | 0.00 | 1.00 | 97.3 | 100.0 | 22.7 | 100.0 | 100.0 | 22.2 | 0 | 0 | 1957.5 | 0.1139 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/fp8/us-east-1, venice, baidu/fp8, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 11.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseten/fast | unknown | no | 90.5 | 137 | 0 | 1.00 | 68.2 | 100.0 | 50.0 | 100.0 | 100.0 | 4.20 | 0 | 0 | 254.5 | 0.0542 |
| cloudflare | unknown | yes | 89.5 | 143 | 0 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 832.0 | 0.0069 |
| inference-net/us | fp8 | yes | 89.5 | 143 | 0 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 395.0 | 0.0081 |
| doubleword/fp8 | fp8 | yes | 88.8 | 143 | 0.00 | 1.00 | 66.7 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 513.5 | 0.0137 |
| relace/fp4 | fp4 | no | 88.8 | 143 | 0.00 | 1.00 | 68.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 661.0 | 0.0111 |
| venice/fp8 | fp8 | no | 88.8 | 143 | 0.00 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 854.5 | 0.0276 |
| ambient/fp4 | fp4 | yes | 88.1 | 143 | 0 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 688.0 | 0.0044 |
| fireworks/flex | unknown | no | 88.1 | 143 | 0 | 1.00 | 79.2 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 678.5 | 0.0140 |
| sail-research/fp4/us | fp4 | yes | 88.1 | 143 | 0 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1243.5 | 0.0023 |
| baseten | unknown | no | 87.4 | 143 | 0.00 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 346.5 | 0.0276 |
| modelrun/fp4 | fp4 | no | 87.4 | 143 | 0.00 | 1.00 | 68.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 746.0 | 0.0096 |
| digitalocean | unknown | no | 86.7 | 143 | 0 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 415.0 | 0.0180 |
| modal | unknown | no | 86.7 | 143 | 0 | 1.00 | 75.0 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 743.0 | 0.0230 |
| parasail/fp8 | fp8 | yes | 86.7 | 143 | 0 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 370.5 | 0.0275 |
| primalabs | unknown | yes | 86.7 | 143 | 0 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 461.5 | 0.0221 |
| wafer/us | mxfp4 | yes | 86.7 | 143 | 0 | 1.00 | 75.0 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 515.5 | 0.0048 |
| alibaba | unknown | yes | 86.0 | 143 | 0.00 | 1.00 | 68.8 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 841.0 | 0.0163 |
| coreweave/fp8 | fp8 | yes | 86.0 | 143 | 0.00 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 411.0 | 0.0279 |
| fireworks/spot | unknown | no | 86.0 | 143 | 0.00 | 1.00 | 79.2 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 744.5 | 0.0135 |
| inference-net/fp8 | fp8 | yes | 86.0 | 143 | 0.00 | 1.00 | 70.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 375.5 | 0.0049 |
| krea/fp8 | fp8 | yes | 86.0 | 143 | 0.00 | 1.00 | 77.1 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 358.0 | 0.0269 |
| morph/fp8 | fp8 | yes | 86.0 | 143 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 382.5 | 0.0066 |
| fireworks/us | unknown | no | 85.3 | 143 | 0 | 1.00 | 68.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 400.0 | 0.0413 |
| particle-ai/us/flex | unknown | yes | 85.3 | 143 | 0 | 1.00 | 68.8 | 95.8 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 814.5 | 0.0061 |
| primeintellect | unknown | no | 85.3 | 143 | 0 | 1.00 | 77.1 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 368.5 | 0.0273 |
| reka | unknown | no | 85.3 | 143 | 0 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 429.0 | 0.0098 |
| sail-research/fp4 | fp4 | yes | 85.3 | 143 | 0 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1227.5 | 0.0020 |
| inceptron/fp4 | fp4 | yes | 84.6 | 143 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 549.0 | 0.0146 |
| pareto-inference/fp8 | fp8 | yes | 84.6 | 143 | 0.00 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 904.5 | 0.0137 |
| crusoe/fp8 | fp8 | yes | 83.9 | 143 | 0 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 553.0 | 0.0197 |
| wafer/mxfp4 | mxfp4 | yes | 83.9 | 143 | 0 | 1.00 | 72.9 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 518.0 | 0.0041 |
| morph/fast | fp8 | yes | 83.7 | 141 | 0 | 1.00 | 68.8 | 100.0 | 54.2 | 100.0 | 100.0 | 1.40 | 0 | 0 | 315.5 | 0.0533 |
| deepinfra/fp8 | fp8 | yes | 83.2 | 143 | 0.00 | 1.00 | 62.5 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 514.0 | 0.0086 |
| fireworks | unknown | no | 83.2 | 143 | 0.00 | 1.00 | 83.3 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 745.5 | 0.0052 |
| google-vertex/global | unknown | yes | 83.2 | 143 | 0.00 | 1.00 | 66.7 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 476.0 | 0.0274 |
| siliconflow/fp8 | fp8 | no | 83.2 | 143 | 0.00 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1888.5 | 0.0138 |
| tenstorrent/fp8 | fp8 | yes | 83.2 | 143 | 0.00 | 1.00 | 64.6 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 610.0 | 0.0052 |
| deepinfra/fp8/flex | fp8 | yes | 82.9 | 140 | 0.00 | 1.00 | 79.2 | 100.0 | 56.5 | 100.0 | 100.0 | 2.10 | 0 | 0 | 885.0 | 0.0067 |
| mistral/fp8 | fp8 | yes | 82.5 | 143 | 0 | 1.00 | 70.8 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1402.5 | 0.0274 |
| modal/fast | unknown | no | 82.5 | 143 | 0 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 377.0 | 0.0455 |
| particle-ai/us | unknown | yes | 82.5 | 143 | 0 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 339.0 | 0.0073 |
| cohere/fp8 | fp8 | yes | 81.8 | 143 | 0.00 | 1.00 | 70.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 387.0 | 0.0104 |
| makora/fp8 | fp8 | yes | 80.4 | 143 | 0.00 | 1.00 | 79.2 | 100.0 | 58.3 | 100.0 | 95.8 | 0.00 | 0 | 0 | 388.0 | 0.0154 |
| ionstream | unknown | yes | 79.7 | 143 | 0 | 1.00 | 58.3 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 370.0 | 0.0183 |
| river | unknown | yes | 79.0 | 143 | 0.00 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 562.5 | 0.0111 |
| pearl-research/fp4 | fp4 | yes | 77.6 | 143 | 0.00 | 1.00 | 79.2 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 778.0 | 0.0058 |
| featherless/fp8 | fp8 | yes | 76.6 | 141 | 0 | 1.00 | 70.2 | 100.0 | 58.3 | 100.0 | 100.0 | 1.40 | 0 | 0 | 1114.5 | 0.0205 |
| baidu/fp8 | fp8 | no | 76.2 | 143 | 0.00 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1215.0 | 0.0258 |
| near-ai | unknown | no | 76.2 | 143 | 0.00 | 1.00 | 64.6 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1361.0 | 0.0278 |
| nebius/fp4 | fp4 | yes | 75.5 | 143 | 0 | 1.00 | 85.4 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 364.5 | 0.0283 |
| streamlake/fp8 | fp8 | no | 69.9 | 143 | 0 | 1.00 | 66.7 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1871.0 | 0.0097 |
| deepseek | unknown | no | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: sail-research/fp4/us, sail-research/fp4, wafer/us, particle-ai/us/flex, ambient/fp4, particle-ai/us, tenstorrent/fp8, morph/fp8, pearl-research/fp4, wafer/mxfp4, cloudflare, deepinfra/fp8/flex, inference-net/us, inference-net/fp8, deepinfra/fp8, modelrun/fp4, reka, streamlake/fp8, cohere/fp8, river, relace/fp4, fireworks/flex, pareto-inference/fp8, doubleword/fp8, fireworks/spot, siliconflow/fp8, inceptron/fp4, makora/fp8, alibaba, digitalocean, ionstream, crusoe/fp8, featherless/fp8, primalabs, modal, baidu/fp8, krea/fp8, primeintellect, google-vertex/global, nebius/fp4, coreweave/fp8, near-ai, venice/fp8, mistral/fp8, fireworks, baseten, parasail/fp8, deepseek, fireworks/us, modal/fast, morph/fast, baseten/fast. Prompts with no plurality (excluded from exact match): 1.

## mistral-large-4-0 (`mistralai/mistral-large-4-0`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mistral/zdr | unknown | yes | 100.0 | 144 | n/a | 1.00 | 100.0 | 41.7 | 75.0 | 100.0 | 91.7 | 0.00 | 0 | 18 | 3278.0 | 0.1253 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: mistral/zdr. Prompts with no plurality (excluded from exact match): 0.

## glm-5.3-flash (`z-ai/glm-5.3-flash`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| darkbloom/fp4 | fp4 | yes | 99.3 | 144 | 0 | 1.00 | 100.0 | 100.0 | 91.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1839.5 | 0.0061 |
| pareto-inference/nvfp4 | nvfp4 | yes | 99.3 | 144 | 0 | 1.00 | 100.0 | 100.0 | 91.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1052.5 | 0.0036 |
| coreweave/nvfp4 | nvfp4 | yes | 98.6 | 144 | 0.00 | 1.00 | 97.9 | 100.0 | 95.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 651.0 | 0.0114 |
| deepinfra/fp4 | fp4 | yes | 97.9 | 144 | 0 | 1.00 | 100.0 | 100.0 | 91.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 594.0 | 0.0145 |
| makora/fp4 | fp4 | yes | 97.9 | 144 | 0 | 1.00 | 97.9 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 415.5 | 0.0127 |
| relace/fp4 | fp4 | yes | 97.9 | 144 | 0 | 1.00 | 97.9 | 100.0 | 91.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1111.0 | 0.0033 |
| sail-research/us | fp4 | yes | 97.8 | 92 | 0.00 | 1.00 | 97.4 | 100.0 | 85.7 | 100.0 | 100.0 | 36.1 | 0 | 0 | 5141.0 | 0.0096 |
| baidu/fp8 | fp8 | no | 97.3 | 110 | 0 | 1.00 | 97.5 | 100.0 | 88.9 | 100.0 | 100.0 | 23.6 | 0 | 0 | 2688.5 | 0.0108 |
| friendli/zdr | unknown | yes | 97.2 | 144 | 0.00 | 1.00 | 97.9 | 100.0 | 95.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 330.5 | 0.0144 |
| mistral | unknown | yes | 97.2 | 144 | 0.00 | 1.00 | 97.9 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 811.0 | 0.0145 |
| nebius/fp4 | fp4 | yes | 97.2 | 144 | 0.00 | 1.00 | 97.9 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 911.5 | 0.0145 |
| river | unknown | yes | 97.2 | 144 | 0.00 | 1.00 | 95.8 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 598.0 | 0.0115 |
| venice | unknown | no | 97.2 | 144 | 0.00 | 1.00 | 97.9 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 534.0 | 0.0153 |
| fireworks/flex | unknown | no | 96.5 | 144 | 0 | 1.00 | 100.0 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 559.5 | 0.0072 |
| near-ai/fp8 | fp8 | yes | 96.5 | 144 | 0 | 1.00 | 97.9 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1464.0 | 0.0087 |
| crusoe/fp4 | fp4 | yes | 95.8 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 785.5 | 0.0116 |
| inceptron/fp8 | fp8 | yes | 95.8 | 144 | 0.00 | 1.00 | 95.8 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 505.5 | 0.0136 |
| parasail/fp8 | fp8 | yes | 95.8 | 144 | 0.00 | 1.00 | 97.9 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 528.5 | 0.0144 |
| particle-ai/nvfp4 | nvfp4 | yes | 95.8 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 91.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 400.0 | 0.0117 |
| reka | unknown | yes | 95.8 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 91.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 485.5 | 0.0109 |
| siliconflow/fp8 | fp8 | no | 95.8 | 144 | 0.00 | 1.00 | 97.9 | 100.0 | 91.7 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1429.0 | 0.0099 |
| baseten/fp8 | fp8 | no | 95.7 | 140 | 0.00 | 1.00 | 97.9 | 100.0 | 83.3 | 100.0 | 100.0 | 2.80 | 0 | 0 | 497.0 | 0.0139 |
| parasail/fast | fp4 | yes | 95.7 | 139 | 0.00 | 1.00 | 97.9 | 100.0 | 91.3 | 100.0 | 100.0 | 3.50 | 0 | 0 | 454.0 | 0.0168 |
| sail-research/fp4 | fp4 | yes | 95.5 | 88 | 0.00 | 1.00 | 97.2 | 100.0 | 92.9 | 100.0 | 100.0 | 38.9 | 0 | 0 | 4548.5 | 0.0075 |
| cohere/nvfp4 | nvfp4 | yes | 95.1 | 144 | 0 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 515.0 | 0.0072 |
| fireworks | unknown | no | 95.1 | 144 | 0 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 602.5 | 0.0146 |
| modal/fp4 | fp4 | no | 94.4 | 144 | 0.00 | 1.00 | 97.9 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 451.0 | 0.0146 |
| fireworks/us | unknown | no | 93.8 | 144 | 0 | 1.00 | 97.9 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 386.5 | 0.0216 |
| z-ai/fp8 | fp8 | no | 91.7 | 144 | 0.00 | 1.00 | 97.9 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1655.5 | 0.0145 |
| digitalocean | unknown | no | 90.3 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 620.5 | 0.0108 |
| inference-net/fp4 | fp4 | yes | 88.2 | 144 | 0 | 1.00 | 97.9 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 449.5 | 0.0105 |
| kt | unknown | no | 88.2 | 144 | 0 | 1.00 | 85.4 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 662.5 | 0.0114 |
| wafer/us | nvfp4 | yes | 86.1 | 144 | 0.00 | 1.00 | 91.7 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 338.0 | 0.0043 |
| inference-net/us | fp4 | yes | 84.7 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 95.8 | 0.00 | 0 | 0 | 761.0 | 0.0106 |
| wafer/nvfp4 | nvfp4 | yes | 83.3 | 144 | 0.00 | 1.00 | 91.7 | 100.0 | 75.0 | 91.7 | 100.0 | 0.00 | 0 | 0 | 359.0 | 0.0064 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, pareto-inference/nvfp4, wafer/us, darkbloom/fp4, wafer/nvfp4, cohere/nvfp4, fireworks/flex, near-ai/fp8, siliconflow/fp8, inference-net/us, inference-net/fp4, digitalocean, reka, kt, coreweave/nvfp4, river, particle-ai/nvfp4, crusoe/fp4, makora/fp4, inceptron/fp8, baidu/fp8, mistral, nebius/fp4, modal/fp4, fireworks, friendli/zdr, parasail/fp8, baseten/fp8, venice, deepinfra/fp4, z-ai/fp8, sail-research/us, sail-research/fp4, parasail/fast, fireworks/us. Prompts with no plurality (excluded from exact match): 0.

## gemma-4-31b-it (`google/gemma-4-31b-it`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| open-inference/bf16 | bf16 | yes | 93.5 | 138 | 0 | 1.00 | 37.5 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 643.0 | 0.0091 |
| deepinfra/fp8/flex | fp8 | yes | 92.8 | 138 | 0.00 | 1.00 | 45.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1258.5 | 0.0137 |
| crusoe | unknown | yes | 92.0 | 138 | 0 | 1.00 | 45.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 380.5 | 0.0125 |
| deepinfra/fp8/priority | fp8 | yes | 89.9 | 138 | 0.00 | 1.00 | 43.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 606.5 | 0.0256 |
| parasail/fp8 | fp8 | yes | 89.9 | 138 | 0.00 | 1.00 | 41.7 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 646.5 | 0.0132 |
| sambanova | unknown | no | 89.1 | 138 | 0 | 1.00 | 47.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1462.5 | 0.0339 |
| primeintellect/fp8 | fp8 | yes | 88.4 | 138 | 0.00 | 1.00 | 45.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 657.5 | 0.0168 |
| siliconflow/fp8 | fp8 | no | 86.9 | 137 | 0.00 | 1.00 | 41.7 | 100.0 | 54.2 | 100.0 | 100.0 | 0.70 | 0 | 0 | 803.0 | 0.0607 |
| friendli/zdr | unknown | yes | 86.2 | 138 | 0 | 1.00 | 39.6 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 286.5 | 0.0125 |
| deepinfra/fp8 | fp8 | yes | 85.5 | 138 | 0.00 | 1.00 | 39.6 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 668.0 | 0.0171 |
| coreweave/fp4 | fp4 | yes | 81.9 | 138 | 0 | 1.00 | 39.6 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 440.0 | 0.0092 |
| modelrun/fp4 | fp4 | no | 81.9 | 138 | 0 | 1.00 | 41.7 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 323.0 | 0.0111 |
| modal | unknown | no | 80.7 | 135 | 0.00 | 1.00 | 43.8 | 100.0 | 58.3 | 100.0 | 100.0 | 2.10 | 0 | 0 | 315.0 | 0.0243 |
| chutes/fp4 | fp4 | yes | 79.7 | 138 | 0.00 | 1.00 | 35.4 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1900.0 | 0.0107 |
| venice/fp4 | fp4 | no | 79.7 | 138 | 0.00 | 1.00 | 39.6 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 712.5 | 0.0106 |
| deepinfra/turbo | fp4 | yes | 78.3 | 138 | 0.00 | 1.00 | 31.2 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 329.0 | 0.0099 |
| kt | unknown | no | 74.6 | 138 | 0 | 1.00 | 39.6 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 484.0 | 0.0092 |
| nextbit/fp4 | fp4 | yes | 70.3 | 138 | 0 | 1.00 | 29.2 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 776.0 | 0.0110 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: open-inference/bf16, kt, coreweave/fp4, venice/fp4, chutes/fp4, nextbit/fp4, modelrun/fp4, deepinfra/turbo, crusoe, friendli/zdr, parasail/fp8, deepinfra/fp8/flex, primeintellect/fp8, deepinfra/fp8, deepinfra/fp8/priority, modal, sambanova, siliconflow/fp8. Prompts with no plurality (excluded from exact match): 6.

## mimo-v2.6-pro (`xiaomi/mimo-v2.6-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8 | fp8 | yes | 96.4 | 138 | 0 | 1.00 | 81.2 | 100.0 | 70.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 632.5 | 0.0343 |
| xiaomi/fp8 | fp8 | no | 95.7 | 138 | 0.00 | 1.00 | 79.2 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1954.5 | 0.0390 |
| primalabs/fp8 | fp8 | yes | 93.5 | 138 | 0 | 1.00 | 79.2 | 100.0 | 62.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 528.0 | 0.2331 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: deepinfra/fp8, xiaomi/fp8, primalabs/fp8. Prompts with no plurality (excluded from exact match): 6.

## Footer

- Rows: 20160; errors 344; misrouted 0; truncated (finish_reason length) 37; skipped by runtime budget stop 0.
- Prompts kept 144 of 144; dropped for budget: 0 ().
- Estimate before sending: $6.3702; billed: $3.3367; cap $7.75; runtime budget stop: False.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
