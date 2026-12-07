# Bitdepth scorecard 2026-12-07

Run `2026-12-07-live`, source `live`, started 2026-12-07T20:49:58Z, finished 2026-12-07T22:50:23Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/bf16 | bf16 | yes | 98.6 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2591.0 | 0.0045 |
| groq | unknown | yes | 97.9 | 144 | 0 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 376.5 | 0.0344 |
| nebius/fp4 | fp4 | yes | 97.9 | 144 | 0 | 1.00 | 100.0 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 1 | 493.0 | 0.0172 |
| baseten/fp4 | fp4 | no | 97.2 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 1 | 423.5 | 0.0126 |
| cerebras/fp16 | fp16 | yes | 97.2 | 144 | 0.00 | 1.00 | 97.9 | 100.0 | 91.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 275.0 | 0.0374 |
| crusoe/bf16 | bf16 | yes | 97.2 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 433.0 | 0.0064 |
| baseten/fp4/us | fp4 | no | 96.5 | 144 | 0 | 1.00 | 100.0 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 474.0 | 0.0127 |
| near-ai/fp4 | fp4 | yes | 96.5 | 141 | 0 | 1.00 | 100.0 | 100.0 | 78.3 | 100.0 | 100.0 | 2.10 | 0 | 0 | 1631.0 | 0.0036 |
| parasail/fast | fp4 | yes | 96.5 | 144 | 0 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 496.5 | 0.0192 |
| parasail/fp4 | fp4 | yes | 96.5 | 144 | 0 | 1.00 | 97.9 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 574.5 | 0.0146 |
| primeintellect/fp4 | fp4 | yes | 96.5 | 144 | 0 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 474.0 | 0.0107 |
| sambanova | unknown | no | 95.8 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 684.5 | 0.0199 |
| amazon-bedrock/eu-west-1 | unknown | no | 95.1 | 144 | 0 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 695.0 | 0.0211 |
| digitalocean | unknown | no | 95.1 | 144 | 0 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1938.0 | 0.0083 |
| akashml/fp4 | fp4 | yes | 93.8 | 144 | 0 | 1.00 | 100.0 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 1 | 641.0 | 0.0041 |
| amazon-bedrock | unknown | no | 93.8 | 144 | 0 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 2 | 261.0 | 0.0182 |
| coreweave/fp4 | fp4 | yes | 93.1 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 811.5 | 0.0040 |
| venice/int4 | int4 | no | 91.0 | 144 | 0 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 2 | 1456.0 | 0.0039 |
| google-vertex/global | unknown | yes | 88.2 | 144 | 0 | 1.00 | 91.7 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 409.5 | 0.0108 |
| siliconflow/fp8 | fp8 | no | 72.9 | 144 | 0 | 1.00 | 87.5 | 0.00 | 70.8 | 100.0 | 91.7 | 0.00 | 0 | 0 | 1424.5 | 0.0215 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 0.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8 | fp8 | yes | 85.8 | 134 | 6 | 1.00 | 97.9 | 100.0 | 62.5 | 100.0 | 95.8 | 0.00 | 0 | 0 | 729.5 | 0.1087 |
| deepinfra/fp8/flex | fp8 | yes | 85.8 | 134 | 4 | 1.00 | 97.9 | 100.0 | 62.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1350.0 | 0.0404 |
| deepinfra/fp8/priority | fp8 | yes | 84.3 | 134 | 1 | 1.00 | 97.9 | 100.0 | 58.3 | 100.0 | 95.8 | 0.00 | 0 | 0 | 765.0 | 0.0711 |
| relace/fp4 | fp4 | no | 78.4 | 134 | 4 | 1.00 | 100.0 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 813.5 | 0.0612 |
| alibaba/fp8/us-east-1 | fp8 | yes | 77.6 | 134 | 4.00 | 1.00 | 97.9 | 100.0 | 58.3 | 100.0 | 91.7 | 0.00 | 0 | 0 | 2015.5 | 0.1394 |
| baidu/fp8 | fp8 | no | 77.6 | 134 | 5.50 | 1.00 | 97.9 | 100.0 | 58.3 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1540.0 | 0.0604 |
| alibaba/fp8 | fp8 | yes | 73.9 | 134 | 4 | 1.00 | 97.9 | 100.0 | 62.5 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1942.0 | 0.1282 |
| siliconflow/fp8 | fp8 | no | 65.7 | 134 | 3.00 | 1.00 | 97.9 | 100.0 | 58.3 | 100.0 | 95.8 | 0.00 | 0 | 0 | 2057.0 | 0.0803 |
| azure/us | unknown | no | 59.7 | 134 | 1.00 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1162.0 | 0.1743 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: baidu/fp8, relace/fp4, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/fp8/us-east-1, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 10.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseten/fast | unknown | no | 89.9 | 139 | 0.00 | 1.00 | 78.3 | 100.0 | 47.8 | 100.0 | 100.0 | 2.80 | 0 | 0 | 254.0 | 0.0533 |
| sail-research/fp4/us | fp4 | yes | 89.3 | 140 | 0 | 1.00 | 70.2 | 100.0 | 43.5 | 100.0 | 100.0 | 2.10 | 0 | 0 | 2561.0 | 0.0020 |
| cohere/fp8 | fp8 | yes | 88.8 | 143 | 0.00 | 1.00 | 77.1 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 481.0 | 0.0045 |
| sail-research/fp4 | fp4 | yes | 88.7 | 141 | 0.00 | 1.00 | 74.5 | 100.0 | 50.0 | 100.0 | 100.0 | 1.40 | 0 | 0 | 3326.0 | 0.0013 |
| particle-ai/us/fast | unknown | yes | 88.1 | 143 | 0 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 302.0 | 0.0462 |
| ambient/fp4 | fp4 | yes | 87.4 | 143 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1571.0 | 0.0044 |
| doubleword/fp8 | fp8 | yes | 87.4 | 143 | 0.00 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 546.5 | 0.0140 |
| fireworks | unknown | no | 87.4 | 143 | 0.00 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 775.5 | 0.0146 |
| fireworks/flex | unknown | no | 86.7 | 143 | 0 | 1.00 | 85.4 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 509.0 | 0.0140 |
| fireworks/ultrafast | unknown | no | 86.7 | 143 | 0 | 1.00 | 70.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 271.5 | 0.1108 |
| parasail/fp8 | fp8 | yes | 86.7 | 143 | 0 | 1.00 | 79.2 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 395.5 | 0.0276 |
| inceptron/fp4 | fp4 | yes | 86.0 | 143 | 0.00 | 1.00 | 83.3 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 513.0 | 0.0186 |
| inference-net/fp8 | fp8 | yes | 86.0 | 143 | 0.00 | 1.00 | 68.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 354.5 | 0.0041 |
| inference-net/us | fp8 | yes | 86.0 | 143 | 0.00 | 1.00 | 77.1 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 375.5 | 0.0087 |
| makora/fp8 | fp8 | yes | 86.0 | 143 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 420.0 | 0.0148 |
| pareto-inference/fp8 | fp8 | yes | 86.0 | 143 | 0.00 | 1.00 | 75.0 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1462.5 | 0.0069 |
| wafer/mxfp4 | mxfp4 | yes | 86.0 | 143 | 0.00 | 1.00 | 77.1 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 336.0 | 0.0040 |
| baseten | unknown | no | 85.3 | 143 | 0 | 1.00 | 75.0 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 430.0 | 0.0278 |
| deepinfra/fp8/flex | fp8 | yes | 85.3 | 143 | 0 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1136.5 | 0.0069 |
| fireworks/us | unknown | no | 85.3 | 143 | 0 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 413.5 | 0.0393 |
| mistral/fp8 | fp8 | yes | 85.3 | 143 | 0 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 507.5 | 0.0280 |
| modal/fast | unknown | no | 85.3 | 143 | 0 | 1.00 | 77.1 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 380.5 | 0.0457 |
| venice/fp8 | fp8 | no | 85.3 | 143 | 0 | 1.00 | 77.1 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 629.5 | 0.0167 |
| fireworks/spot | unknown | no | 85.1 | 94 | 0.00 | 1.00 | 65.8 | 100.0 | 57.1 | 100.0 | 100.0 | 34.0 | 0 | 0 | 766.0 | 0.0079 |
| modal | unknown | no | 84.6 | 143 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 671.0 | 0.0230 |
| morph/fp8 | fp8 | yes | 84.6 | 143 | 0.00 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 551.0 | 0.0063 |
| siliconflow/fp8 | fp8 | no | 84.6 | 143 | 0.00 | 1.00 | 79.2 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 957.0 | 0.0137 |
| cloudflare | unknown | yes | 84.4 | 141 | 0.00 | 1.00 | 75.0 | 100.0 | 58.3 | 100.0 | 100.0 | 1.40 | 0 | 0 | 2332.0 | 0.0055 |
| coreweave/fp8 | fp8 | yes | 83.9 | 143 | 0 | 1.00 | 68.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 403.0 | 0.0278 |
| digitalocean | unknown | no | 83.9 | 143 | 0 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 731.5 | 0.0181 |
| reka | unknown | no | 83.9 | 143 | 0 | 1.00 | 81.2 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 507.5 | 0.0096 |
| wafer/us | mxfp4 | yes | 83.9 | 143 | 0 | 1.00 | 87.5 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 313.0 | 0.0049 |
| alibaba | unknown | yes | 83.2 | 143 | 0.00 | 1.00 | 79.2 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 820.5 | 0.0079 |
| crusoe/fp8 | fp8 | yes | 83.2 | 143 | 0.00 | 1.00 | 77.1 | 100.0 | 62.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 582.0 | 0.0198 |
| crusoe/fp8/fast | fp8 | yes | 83.2 | 143 | 0.00 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 574.0 | 0.0289 |
| primeintellect | unknown | no | 83.2 | 143 | 0.00 | 1.00 | 75.0 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 519.0 | 0.0177 |
| deepinfra/fp8 | fp8 | yes | 82.5 | 143 | 0 | 1.00 | 66.7 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 521.5 | 0.0086 |
| morph/fast | fp8 | yes | 82.5 | 143 | 0 | 1.00 | 77.1 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 311.5 | 0.0548 |
| particle-ai/us | unknown | yes | 81.1 | 143 | 0 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 271.5 | 0.0072 |
| particle-ai/us/flex | unknown | yes | 81.1 | 143 | 0 | 1.00 | 72.9 | 87.5 | 50.0 | 100.0 | 95.8 | 0.00 | 0 | 0 | 682.5 | 0.0060 |
| primalabs | unknown | yes | 81.1 | 143 | 0 | 1.00 | 75.0 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 452.5 | 0.0225 |
| ionstream | unknown | yes | 80.4 | 143 | 0.00 | 1.00 | 66.7 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 513.0 | 0.0184 |
| river | unknown | yes | 79.7 | 143 | 0 | 1.00 | 70.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 724.5 | 0.0110 |
| tenstorrent/fp8 | fp8 | yes | 79.7 | 143 | 0 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 997.0 | 0.0036 |
| nebius/fp4 | fp4 | yes | 79.0 | 143 | 0.00 | 1.00 | 81.2 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 341.5 | 0.0280 |
| relace/fp4 | fp4 | no | 79.0 | 143 | 0.00 | 1.00 | 72.9 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 700.0 | 0.0074 |
| baidu/fp8 | fp8 | no | 78.3 | 143 | 0 | 1.00 | 81.2 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 820.5 | 0.0092 |
| google-vertex/global | unknown | yes | 78.3 | 143 | 0 | 1.00 | 85.4 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 585.5 | 0.0283 |
| pearl-research/fp4 | fp4 | yes | 76.9 | 143 | 0 | 1.00 | 77.1 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 602.0 | 0.0059 |
| near-ai | unknown | no | 76.2 | 143 | 0.00 | 1.00 | 70.8 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2001.0 | 0.0275 |
| featherless/fp8 | fp8 | yes | 72.7 | 143 | 0 | 1.00 | 83.3 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1807.5 | 0.0210 |
| streamlake/fp8 | fp8 | no | 69.9 | 143 | 0 | 1.00 | 68.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1737.0 | 0.0084 |
| deepseek | unknown | no | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: sail-research/fp4/us, sail-research/fp4, wafer/us, particle-ai/us/flex, ambient/fp4, cohere/fp8, particle-ai/us, tenstorrent/fp8, morph/fp8, pearl-research/fp4, wafer/mxfp4, pareto-inference/fp8, cloudflare, deepinfra/fp8/flex, relace/fp4, inference-net/us, inference-net/fp8, alibaba, streamlake/fp8, baidu/fp8, deepinfra/fp8, reka, river, fireworks/flex, doubleword/fp8, fireworks/spot, siliconflow/fp8, deepseek, makora/fp8, venice/fp8, primeintellect, digitalocean, inceptron/fp4, ionstream, crusoe/fp8, featherless/fp8, primalabs, modal, google-vertex/global, nebius/fp4, coreweave/fp8, near-ai, mistral/fp8, fireworks, baseten, parasail/fp8, fireworks/us, particle-ai/us/fast, modal/fast, crusoe/fp8/fast, morph/fast, baseten/fast, fireworks/ultrafast. Prompts with no plurality (excluded from exact match): 1.

## mistral-large-4-0 (`mistralai/mistral-large-4-0`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mistral/zdr | unknown | yes | 100.0 | 144 | n/a | 1.00 | 97.9 | 54.2 | 75.0 | 100.0 | 87.5 | 0.00 | 0 | 19 | 2678.5 | 0.1270 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: mistral/zdr. Prompts with no plurality (excluded from exact match): 0.

## glm-5.3-flash (`z-ai/glm-5.3-flash`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| relace/fp4 | fp4 | yes | 100.0 | 143 | n/a | 1.00 | 100.0 | 100.0 | 91.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 4965.0 | 0.0036 |
| mistral | unknown | yes | 99.3 | 143 | 0 | 1.00 | 97.9 | 100.0 | 95.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 607.5 | 0.0144 |
| darkbloom/fp4 | fp4 | yes | 98.6 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 95.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2103.0 | 0.0061 |
| deepinfra/fp4 | fp4 | yes | 98.6 | 143 | 0.00 | 1.00 | 97.9 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 683.5 | 0.0146 |
| river | unknown | yes | 98.6 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 838.0 | 0.0116 |
| sail-research/fp4 | fp4 | yes | 98.6 | 143 | 0.00 | 1.00 | 97.9 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1654.0 | 0.0144 |
| sail-research/us | fp4 | yes | 98.6 | 143 | 0.00 | 1.00 | 97.9 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2063.0 | 0.0172 |
| cohere/nvfp4 | nvfp4 | yes | 97.9 | 143 | 0 | 1.00 | 100.0 | 100.0 | 95.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 602.5 | 0.0104 |
| crusoe/fp4 | fp4 | yes | 97.9 | 143 | 0 | 1.00 | 97.9 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 859.5 | 0.0116 |
| fireworks/flex | unknown | no | 97.9 | 143 | 0 | 1.00 | 97.9 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 641.0 | 0.0072 |
| inceptron/fp8 | fp8 | yes | 97.9 | 143 | 0 | 1.00 | 97.9 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 779.5 | 0.0144 |
| parasail/fast | fp4 | yes | 97.9 | 143 | 0 | 1.00 | 97.9 | 100.0 | 95.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 538.0 | 0.0180 |
| parasail/fp8 | fp8 | yes | 97.9 | 143 | 0 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 546.5 | 0.0144 |
| pareto-inference/nvfp4 | nvfp4 | yes | 97.9 | 142 | 0 | 1.00 | 100.0 | 100.0 | 87.5 | 100.0 | 100.0 | 0.70 | 0 | 0 | 1015.0 | 0.0043 |
| reka | unknown | yes | 97.9 | 143 | 0 | 1.00 | 97.9 | 100.0 | 91.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 599.5 | 0.0109 |
| near-ai/fp8 | fp8 | yes | 97.8 | 138 | 0 | 1.00 | 97.9 | 100.0 | 91.3 | 100.0 | 100.0 | 3.50 | 0 | 0 | 1469.0 | 0.0086 |
| baseten/fp8 | fp8 | no | 97.2 | 143 | 0.00 | 1.00 | 95.8 | 100.0 | 95.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 551.5 | 0.0145 |
| coreweave/nvfp4 | nvfp4 | yes | 97.2 | 143 | 0.00 | 1.00 | 97.9 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 662.0 | 0.0114 |
| particle-ai/nvfp4 | nvfp4 | yes | 97.2 | 143 | 0.00 | 1.00 | 95.8 | 100.0 | 91.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 525.5 | 0.0117 |
| venice | unknown | no | 97.2 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 91.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1112.5 | 0.0152 |
| baidu/fp8 | fp8 | no | 96.5 | 143 | 0 | 1.00 | 97.9 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1516.0 | 0.0147 |
| friendli/zdr | unknown | yes | 96.5 | 143 | 0 | 1.00 | 95.8 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 415.5 | 0.0144 |
| nebius/fp4 | fp4 | yes | 96.5 | 143 | 0 | 1.00 | 95.8 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 845.5 | 0.0145 |
| fireworks/us | unknown | no | 95.1 | 143 | 0 | 1.00 | 100.0 | 100.0 | 70.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 474.0 | 0.0217 |
| makora/fp4 | fp4 | yes | 95.1 | 143 | 0 | 1.00 | 95.8 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 567.0 | 0.0127 |
| siliconflow/fp8 | fp8 | no | 95.1 | 143 | 0 | 1.00 | 97.9 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1548.0 | 0.0099 |
| fireworks | unknown | no | 94.4 | 143 | 0.00 | 1.00 | 93.8 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 834.0 | 0.0148 |
| modal/fp4 | fp4 | no | 93.7 | 143 | 0 | 1.00 | 97.9 | 95.8 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 625.5 | 0.0145 |
| z-ai/fp8 | fp8 | no | 93.7 | 143 | 0 | 1.00 | 95.8 | 100.0 | 91.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1403.5 | 0.0145 |
| digitalocean | unknown | no | 92.3 | 143 | 0 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 789.0 | 0.0110 |
| inference-net/fp4 | fp4 | yes | 92.3 | 143 | 0 | 1.00 | 95.8 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 564.5 | 0.0101 |
| inference-net/us | fp4 | yes | 91.6 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 592.5 | 0.0126 |
| wafer/nvfp4 | nvfp4 | yes | 90.2 | 143 | 0.00 | 1.00 | 97.9 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 653.0 | 0.0065 |
| kt | unknown | no | 86.6 | 142 | 0 | 1.00 | 83.3 | 100.0 | 83.3 | 100.0 | 100.0 | 0.70 | 0 | 0 | 923.0 | 0.0114 |
| wafer/us | nvfp4 | yes | 82.5 | 143 | 0 | 1.00 | 87.5 | 100.0 | 70.8 | 100.0 | 95.8 | 0.00 | 0 | 0 | 577.5 | 0.0042 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, wafer/us, pareto-inference/nvfp4, darkbloom/fp4, wafer/nvfp4, fireworks/flex, near-ai/fp8, siliconflow/fp8, cohere/nvfp4, particle-ai/nvfp4, digitalocean, reka, kt, coreweave/nvfp4, river, crusoe/fp4, makora/fp4, inference-net/us, inference-net/fp4, baidu/fp8, mistral, nebius/fp4, modal/fp4, inceptron/fp8, fireworks, friendli/zdr, parasail/fp8, baseten/fp8, venice, deepinfra/fp4, z-ai/fp8, sail-research/us, sail-research/fp4, parasail/fast, fireworks/us. Prompts with no plurality (excluded from exact match): 1.

## gemma-4-31b-it (`google/gemma-4-31b-it`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| crusoe | unknown | yes | 94.4 | 142 | 0.00 | 1.00 | 45.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 436.0 | 0.0125 |
| open-inference/bf16 | bf16 | yes | 93.4 | 136 | 0 | 1.00 | 45.7 | 100.0 | 56.5 | 100.0 | 100.0 | 4.20 | 0 | 0 | 837.5 | 0.0087 |
| sambanova | unknown | no | 92.3 | 142 | 0 | 1.00 | 47.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2173.5 | 0.0339 |
| friendli/zdr | unknown | yes | 90.1 | 142 | 0.00 | 1.00 | 45.8 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 342.0 | 0.0124 |
| deepinfra/fp8 | fp8 | yes | 89.4 | 142 | 0 | 1.00 | 45.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 486.0 | 0.0171 |
| makora/fp8 | fp8 | yes | 89.4 | 142 | 0 | 1.00 | 45.8 | 100.0 | 62.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2626.0 | 0.0107 |
| deepinfra/fp8/flex | fp8 | yes | 88.7 | 142 | 0.00 | 1.00 | 43.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1248.0 | 0.0137 |
| deepinfra/fp8/priority | fp8 | yes | 88.7 | 142 | 0.00 | 1.00 | 43.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 510.0 | 0.0256 |
| parasail/fp8 | fp8 | yes | 88.7 | 142 | 0.00 | 1.00 | 41.7 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 692.5 | 0.0132 |
| siliconflow/fp8 | fp8 | no | 87.3 | 126 | 0.00 | 1.00 | 43.9 | 100.0 | 68.2 | 100.0 | 100.0 | 11.1 | 0 | 0 | 827.5 | 0.0555 |
| primeintellect/fp8 | fp8 | yes | 85.9 | 142 | 0.00 | 1.00 | 43.8 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 937.0 | 0.0166 |
| coreweave/fp4 | fp4 | yes | 80.0 | 140 | 0.00 | 1.00 | 39.1 | 100.0 | 54.2 | 100.0 | 100.0 | 1.40 | 0 | 0 | 400.0 | 0.0091 |
| deepinfra/turbo | fp4 | yes | 78.2 | 142 | 0 | 1.00 | 35.4 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 510.5 | 0.0124 |
| nextbit/fp4 | fp4 | yes | 73.2 | 142 | 0.00 | 1.00 | 33.3 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 741.5 | 0.0110 |
| kt | unknown | no | 72.5 | 142 | 0 | 1.00 | 37.5 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 487.0 | 0.0092 |
| chutes/fp4 | fp4 | yes | 71.2 | 59 | 0 | 1.00 | 39.1 | 100.0 | 14.3 | 100.0 | 100.0 | 58.3 | 0 | 0 | 14402.5 | 0.0038 |
| modal | unknown | no | 68.9 | 45 | 0.00 | 1.00 | 42.1 | 100.0 | 75.0 | 100.0 | 100.0 | 68.8 | 0 | 0 | 495.0 | 0.0086 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: chutes/fp4, open-inference/bf16, kt, coreweave/fp4, makora/fp8, nextbit/fp4, deepinfra/turbo, crusoe, friendli/zdr, parasail/fp8, deepinfra/fp8/flex, primeintellect/fp8, deepinfra/fp8, deepinfra/fp8/priority, modal, sambanova, siliconflow/fp8. Prompts with no plurality (excluded from exact match): 2.

## mimo-v2.6-pro (`xiaomi/mimo-v2.6-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| primalabs/fp8 | fp8 | yes | 96.4 | 137 | 8 | 1.00 | 79.2 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 744.5 | 0.2329 |
| deepinfra/fp8 | fp8 | yes | 93.4 | 137 | 0 | 1.00 | 77.1 | 100.0 | 70.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 632.0 | 0.0343 |
| xiaomi/fp8 | fp8 | no | 93.4 | 137 | 0 | 1.00 | 77.1 | 100.0 | 70.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1225.5 | 0.0389 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: deepinfra/fp8, xiaomi/fp8, primalabs/fp8. Prompts with no plurality (excluded from exact match): 7.

## Footer

- Rows: 19872; errors 421; misrouted 0; truncated (finish_reason length) 29; skipped by runtime budget stop 0.
- Prompts kept 144 of 144; dropped for budget: 0 ().
- Estimate before sending: $6.1128; billed: $3.251; cap $7.75; runtime budget stop: False.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
