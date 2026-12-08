# Bitdepth scorecard 2026-12-08

Run `2026-12-08-live`, source `live`, started 2026-12-08T00:33:58Z, finished 2026-12-08T01:35:53Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| amazon-bedrock | unknown | no | 99.3 | 143 | 0 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 400.0 | 0.0181 |
| sambanova | unknown | no | 99.3 | 143 | 0 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1825.0 | 0.0202 |
| baseten/fp4 | fp4 | no | 98.6 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 501.0 | 0.0130 |
| cerebras/fp16 | fp16 | yes | 97.9 | 143 | 0 | 1.00 | 100.0 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 1 | 312.5 | 0.0375 |
| crusoe/bf16 | bf16 | yes | 97.9 | 143 | 0 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 498.5 | 0.0064 |
| deepinfra/bf16 | bf16 | yes | 97.9 | 143 | 0 | 1.00 | 100.0 | 100.0 | 70.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1321.0 | 0.0046 |
| baseten/fp4/us | fp4 | no | 97.2 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 510.0 | 0.0130 |
| near-ai/fp4 | fp4 | yes | 96.8 | 124 | 0.00 | 1.00 | 100.0 | 100.0 | 82.6 | 100.0 | 100.0 | 13.2 | 0 | 0 | 1727.0 | 0.0033 |
| groq | unknown | yes | 96.5 | 143 | 0 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 311.0 | 0.0346 |
| nebius/fp4 | fp4 | yes | 96.5 | 143 | 0 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 558.0 | 0.0176 |
| parasail/fp4 | fp4 | yes | 96.5 | 143 | 0 | 1.00 | 100.0 | 100.0 | 70.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 532.5 | 0.0147 |
| digitalocean | unknown | no | 95.8 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1886.5 | 0.0082 |
| primeintellect/fp4 | fp4 | yes | 95.8 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 548.0 | 0.0109 |
| amazon-bedrock/eu-west-1 | unknown | no | 95.1 | 143 | 0 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 829.0 | 0.0217 |
| coreweave/fp4 | fp4 | yes | 95.1 | 143 | 0 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 920.0 | 0.0041 |
| parasail/fast | fp4 | yes | 94.4 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 472.5 | 0.0196 |
| akashml/fp4 | fp4 | yes | 93.7 | 143 | 0 | 1.00 | 100.0 | 100.0 | 70.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 791.0 | 0.0044 |
| venice/int4 | int4 | no | 93.7 | 143 | 0 | 1.00 | 97.9 | 100.0 | 70.8 | 100.0 | 95.8 | 0.00 | 0 | 3 | 1758.0 | 0.0041 |
| google-vertex/global | unknown | yes | 93.5 | 139 | 0 | 1.00 | 91.7 | 100.0 | 79.2 | 100.0 | 100.0 | 2.80 | 0 | 1 | 482.0 | 0.0107 |
| siliconflow/fp8 | fp8 | no | 62.9 | 143 | 0 | 1.00 | 77.1 | 4.20 | 62.5 | 100.0 | 79.2 | 0.00 | 0 | 0 | 1547.5 | 0.0216 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 1.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| alibaba/fp8/us-east-1 | fp8 | yes | 82.9 | 129 | 6.50 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 95.8 | 0.00 | 0 | 0 | 2045.5 | 0.1338 |
| alibaba/fp8 | fp8 | yes | 81.4 | 129 | 7.50 | 1.00 | 100.0 | 100.0 | 54.2 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1939.0 | 0.1283 |
| relace/fp4 | fp4 | no | 80.6 | 129 | 6 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 95.8 | 0.00 | 0 | 0 | 941.5 | 0.0789 |
| deepinfra/fp8 | fp8 | yes | 77.5 | 129 | 4 | 1.00 | 95.8 | 95.8 | 66.7 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1041.0 | 0.0870 |
| deepinfra/fp8/flex | fp8 | yes | 76.7 | 129 | 4.00 | 1.00 | 100.0 | 100.0 | 58.3 | 100.0 | 91.7 | 0.00 | 0 | 0 | 1525.0 | 0.0624 |
| deepinfra/fp8/priority | fp8 | yes | 73.6 | 129 | 4.00 | 1.00 | 100.0 | 100.0 | 54.2 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1066.0 | 0.0715 |
| siliconflow/fp8 | fp8 | no | 68.2 | 129 | 3 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 95.8 | 0.00 | 0 | 0 | 2174.0 | 0.0348 |
| azure/us | unknown | no | 59.7 | 129 | 1.00 | 1.00 | 100.0 | 100.0 | 58.3 | 100.0 | 91.7 | 0.00 | 0 | 0 | 1078.0 | 0.1748 |
| baidu/fp8 | fp8 | no | 46.8 | 111 | 1 | 1.00 | 100.0 | 100.0 | 28.6 | 100.0 | 100.0 | 12.5 | 0 | 0 | 1592.5 | 0.1283 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/fp8/us-east-1, baidu/fp8, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 15.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pareto-inference/fp8 | fp8 | yes | 100.0 | 11 | n/a | 1.00 | 80.0 | n/a | 66.7 | 100.0 | 100.0 | 92.4 | 0 | 0 | 1116.0 | 0.0006 |
| cloudflare | unknown | yes | 90.2 | 143 | 0.00 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 984.5 | 0.0037 |
| ambient/fp4 | fp4 | yes | 89.5 | 143 | 0 | 1.00 | 68.8 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 663.5 | 0.0043 |
| doubleword/fp8 | fp8 | yes | 89.5 | 143 | 0 | 1.00 | 77.1 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 510.0 | 0.0138 |
| primeintellect | unknown | no | 89.5 | 143 | 0 | 1.00 | 72.9 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 419.5 | 0.0175 |
| baseten/fast | unknown | no | 89.0 | 136 | 0 | 1.00 | 72.3 | 100.0 | 40.9 | 100.0 | 100.0 | 4.90 | 0 | 0 | 225.0 | 0.0528 |
| modal | unknown | no | 88.8 | 143 | 0.00 | 1.00 | 77.1 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 760.5 | 0.0231 |
| sail-research/fp4/us | fp4 | yes | 88.8 | 143 | 0.00 | 1.00 | 75.0 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1130.5 | 0.0022 |
| fireworks | unknown | no | 88.1 | 143 | 0 | 1.00 | 72.9 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 808.5 | 0.0056 |
| sail-research/fp4 | fp4 | yes | 88.1 | 143 | 0 | 1.00 | 75.0 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1165.5 | 0.0015 |
| crusoe/fp8 | fp8 | yes | 87.4 | 143 | 0.00 | 1.00 | 68.8 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 573.5 | 0.0196 |
| crusoe/fp8/fast | fp8 | yes | 87.4 | 143 | 0.00 | 1.00 | 77.1 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 509.5 | 0.0337 |
| parasail/fp8 | fp8 | yes | 87.4 | 143 | 0.00 | 1.00 | 79.2 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 463.5 | 0.0274 |
| siliconflow/fp8 | fp8 | no | 87.4 | 143 | 0.00 | 1.00 | 79.2 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1241.0 | 0.0084 |
| fireworks/flex | unknown | no | 86.7 | 143 | 0 | 1.00 | 77.1 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 771.5 | 0.0140 |
| inference-net/fp8 | fp8 | yes | 86.7 | 143 | 0 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 387.0 | 0.0049 |
| particle-ai/us | unknown | yes | 86.7 | 143 | 0 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 339.0 | 0.0069 |
| alibaba | unknown | yes | 86.0 | 143 | 0.00 | 1.00 | 75.0 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 831.0 | 0.0159 |
| deepinfra/fp8 | fp8 | yes | 86.0 | 143 | 0.00 | 1.00 | 68.8 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 484.0 | 0.0086 |
| inference-net/us | fp8 | yes | 86.0 | 143 | 0.00 | 1.00 | 75.0 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 378.5 | 0.0080 |
| primalabs | unknown | yes | 86.0 | 143 | 0.00 | 1.00 | 77.1 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 486.5 | 0.0128 |
| baseten | unknown | no | 85.3 | 143 | 0 | 1.00 | 72.9 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 415.0 | 0.0277 |
| deepinfra/fp8/flex | fp8 | yes | 85.3 | 143 | 0 | 1.00 | 70.8 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 783.5 | 0.0069 |
| digitalocean | unknown | no | 85.3 | 143 | 0 | 1.00 | 72.9 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 542.5 | 0.0180 |
| fireworks/ultrafast | unknown | no | 85.3 | 143 | 0 | 1.00 | 70.8 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 257.0 | 0.1105 |
| morph/fp8 | fp8 | yes | 85.3 | 143 | 0 | 1.00 | 70.8 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 956.5 | 0.0052 |
| particle-ai/us/fast | unknown | yes | 85.3 | 143 | 0 | 1.00 | 70.8 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 298.0 | 0.0397 |
| cohere/fp8 | fp8 | yes | 84.6 | 143 | 0.00 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 569.0 | 0.0022 |
| coreweave/fp8 | fp8 | yes | 84.6 | 143 | 0.00 | 1.00 | 66.7 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 401.5 | 0.0227 |
| makora/fp8 | fp8 | yes | 84.6 | 143 | 0.00 | 1.00 | 81.2 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 410.0 | 0.0147 |
| morph/fast | fp8 | yes | 84.6 | 143 | 0.00 | 1.00 | 77.1 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 296.5 | 0.0512 |
| reka | unknown | no | 84.6 | 143 | 0.00 | 1.00 | 77.1 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 438.0 | 0.0095 |
| fireworks/spot | unknown | no | 83.9 | 143 | 0 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 855.5 | 0.0140 |
| modal/fast | unknown | no | 83.9 | 143 | 0 | 1.00 | 68.8 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 372.5 | 0.0459 |
| wafer/us | mxfp4 | yes | 83.9 | 143 | 0 | 1.00 | 75.0 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 338.0 | 0.0048 |
| fireworks/us | unknown | no | 83.2 | 143 | 0.00 | 1.00 | 68.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 375.5 | 0.0403 |
| google-vertex/global | unknown | yes | 83.2 | 143 | 0.00 | 1.00 | 66.7 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 503.5 | 0.0276 |
| mistral/fp8 | fp8 | yes | 83.2 | 143 | 0.00 | 1.00 | 70.8 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 547.5 | 0.0279 |
| wafer/mxfp4 | mxfp4 | yes | 81.8 | 143 | 0.00 | 1.00 | 83.3 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 361.5 | 0.0039 |
| inceptron/fp4 | fp4 | yes | 81.1 | 143 | 0 | 1.00 | 68.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 474.0 | 0.0173 |
| river | unknown | yes | 81.1 | 143 | 0 | 1.00 | 77.1 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 708.5 | 0.0108 |
| venice/fp8 | fp8 | no | 81.1 | 143 | 0 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 916.0 | 0.0124 |
| tenstorrent/fp8 | fp8 | yes | 79.7 | 143 | 0 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 839.5 | 0.0029 |
| particle-ai/us/flex | unknown | yes | 78.3 | 143 | 0 | 1.00 | 72.9 | 75.0 | 45.8 | 100.0 | 91.7 | 0.00 | 0 | 1 | 512.5 | 0.0062 |
| ionstream | unknown | yes | 77.6 | 143 | 0.00 | 1.00 | 66.7 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 453.0 | 0.0175 |
| nebius/fp4 | fp4 | yes | 77.6 | 143 | 0.00 | 1.00 | 87.5 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 399.5 | 0.0285 |
| pearl-research/fp4 | fp4 | yes | 76.2 | 143 | 0.00 | 1.00 | 79.2 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 633.0 | 0.0059 |
| near-ai | unknown | no | 74.1 | 143 | 0 | 1.00 | 66.7 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2009.0 | 0.0279 |
| featherless/fp8 | fp8 | yes | 73.9 | 142 | 0 | 1.00 | 68.8 | 100.0 | 45.8 | 100.0 | 100.0 | 0.70 | 0 | 0 | 1845.0 | 0.0194 |
| streamlake/fp8 | fp8 | no | 73.4 | 143 | 0.00 | 1.00 | 68.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2740.5 | 0.0089 |
| relace/fp4 | fp4 | no | 72.7 | 143 | 0 | 1.00 | 66.7 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 785.0 | 0.0075 |
| baidu/fp8 | fp8 | no | 62.2 | 143 | 0.00 | 1.00 | 87.5 | 95.8 | 58.3 | 95.8 | 95.8 | 0.00 | 0 | 0 | 1017.5 | 0.0275 |
| deepseek | unknown | no | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: sail-research/fp4/us, sail-research/fp4, wafer/us, particle-ai/us/flex, ambient/fp4, cohere/fp8, particle-ai/us, tenstorrent/fp8, morph/fp8, pearl-research/fp4, wafer/mxfp4, pareto-inference/fp8, cloudflare, deepinfra/fp8/flex, relace/fp4, inference-net/us, inference-net/fp8, streamlake/fp8, deepinfra/fp8, reka, river, fireworks/flex, doubleword/fp8, fireworks/spot, siliconflow/fp8, deepseek, makora/fp8, alibaba, venice/fp8, primeintellect, digitalocean, inceptron/fp4, ionstream, crusoe/fp8, featherless/fp8, primalabs, modal, baidu/fp8, google-vertex/global, nebius/fp4, coreweave/fp8, near-ai, mistral/fp8, fireworks, baseten, parasail/fp8, fireworks/us, particle-ai/us/fast, modal/fast, crusoe/fp8/fast, morph/fast, baseten/fast, fireworks/ultrafast. Prompts with no plurality (excluded from exact match): 1.

## Footer

- Rows: 11808; errors 326; misrouted 0; truncated (finish_reason length) 8; skipped by runtime budget stop 0.
- Prompts kept 144 of 144; dropped for budget: 0 ().
- Estimate before sending: $4.4427; billed: $2.1388; cap $7.75; runtime budget stop: False.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
