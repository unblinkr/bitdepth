# Bitdepth scorecard 2026-12-06

Run `2026-12-06-live`, source `live`, started 2026-12-06T16:25:48Z, finished 2026-12-06T18:45:24Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/bf16 | bf16 | yes | 99.3 | 144 | 0 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 3078.0 | 0.0045 |
| cerebras/fp16 | fp16 | yes | 98.6 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 244.5 | 0.0376 |
| crusoe/bf16 | bf16 | yes | 98.6 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 457.0 | 0.0066 |
| near-ai/fp4 | fp4 | yes | 98.6 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1379.0 | 0.0037 |
| parasail/fast | fp4 | yes | 97.9 | 144 | 0 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 503.0 | 0.0198 |
| baseten/fp4 | fp4 | no | 97.2 | 144 | 0.00 | 1.00 | 97.9 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 2 | 384.5 | 0.0131 |
| groq | unknown | yes | 97.2 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 281.5 | 0.0346 |
| parasail/fp4 | fp4 | yes | 97.2 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 627.0 | 0.0151 |
| baseten/fp4/us | fp4 | no | 96.5 | 144 | 0 | 1.00 | 97.9 | 95.8 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 2 | 400.0 | 0.0132 |
| coreweave/fp4 | fp4 | yes | 96.5 | 144 | 0 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 1 | 620.5 | 0.0041 |
| nebius/fp4 | fp4 | yes | 95.8 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 431.5 | 0.0178 |
| amazon-bedrock/eu-west-1 | unknown | no | 95.1 | 144 | 0 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 666.0 | 0.0213 |
| digitalocean | unknown | no | 95.1 | 144 | 0 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 2069.0 | 0.0084 |
| primeintellect/fp4 | fp4 | yes | 94.4 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 70.8 | 100.0 | 100.0 | 0.00 | 0 | 1 | 491.5 | 0.0109 |
| amazon-bedrock | unknown | no | 93.8 | 144 | 0 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 261.0 | 0.0183 |
| sambanova | unknown | no | 92.3 | 143 | 0 | 1.00 | 100.0 | 100.0 | 78.3 | 100.0 | 100.0 | 0.70 | 0 | 0 | 425.0 | 0.0203 |
| akashml/fp4 | fp4 | yes | 91.7 | 144 | 0.00 | 1.00 | 100.0 | 100.0 | 70.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 681.5 | 0.0043 |
| google-vertex/global | unknown | yes | 91.7 | 144 | 0.00 | 1.00 | 91.7 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 406.5 | 0.0109 |
| venice/int4 | int4 | no | 90.3 | 144 | 0.00 | 1.00 | 89.6 | 100.0 | 79.2 | 100.0 | 95.8 | 0.00 | 0 | 5 | 1603.5 | 0.0042 |
| siliconflow/fp8 | fp8 | no | 70.8 | 144 | 0.00 | 1.00 | 83.3 | 20.8 | 66.7 | 100.0 | 87.5 | 0.00 | 0 | 0 | 1684.0 | 0.0215 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 0.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8/flex | fp8 | yes | 88.2 | 127 | 7 | 1.00 | 100.0 | 100.0 | 58.3 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1268.5 | 0.0481 |
| venice | unknown | no | 88.2 | 127 | 8 | 1.00 | 100.0 | 100.0 | 62.5 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1012.0 | 0.0693 |
| deepinfra/fp8/priority | fp8 | yes | 87.4 | 127 | 4.00 | 1.00 | 100.0 | 100.0 | 62.5 | 100.0 | 95.8 | 0.00 | 0 | 0 | 678.5 | 0.0672 |
| deepinfra/fp8 | fp8 | yes | 85.8 | 127 | 7.50 | 1.00 | 100.0 | 100.0 | 62.5 | 100.0 | 95.8 | 0.00 | 0 | 0 | 672.0 | 0.1032 |
| relace/fp4 | fp4 | no | 84.3 | 127 | 3.50 | 1.00 | 100.0 | 100.0 | 62.5 | 100.0 | 95.8 | 0.00 | 0 | 0 | 772.5 | 0.0791 |
| alibaba/fp8/us-east-1 | fp8 | yes | 81.1 | 127 | 4.00 | 1.00 | 100.0 | 100.0 | 62.5 | 100.0 | 95.8 | 0.00 | 0 | 0 | 2102.5 | 0.1360 |
| alibaba/fp8 | fp8 | yes | 77.2 | 127 | 8 | 1.00 | 100.0 | 100.0 | 62.5 | 100.0 | 95.8 | 0.00 | 0 | 0 | 2015.0 | 0.1288 |
| baidu/fp8 | fp8 | no | 75.6 | 127 | 5 | 1.00 | 100.0 | 100.0 | 62.5 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1664.5 | 0.0228 |
| siliconflow/fp8 | fp8 | no | 66.1 | 127 | 5 | 1.00 | 100.0 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2498.5 | 0.0807 |
| azure/us | unknown | no | 59.8 | 127 | 1 | 1.00 | 100.0 | 100.0 | 62.5 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1084.5 | 0.1749 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: baidu/fp8, relace/fp4, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/fp8/us-east-1, venice, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 17.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseten/fast | unknown | no | 92.8 | 138 | 0.00 | 1.00 | 73.9 | 100.0 | 52.2 | 100.0 | 100.0 | 4.20 | 0 | 0 | 325.0 | 0.0528 |
| primeintellect | unknown | no | 88.9 | 144 | 0.00 | 1.00 | 70.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 433.0 | 0.0174 |
| cloudflare | unknown | yes | 88.2 | 144 | 0 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1092.5 | 0.0067 |
| fireworks/us | unknown | no | 88.2 | 144 | 0 | 1.00 | 79.2 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 359.5 | 0.0413 |
| particle-ai/us | unknown | yes | 88.2 | 144 | 0 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 321.0 | 0.0071 |
| crusoe/fp8 | fp8 | yes | 87.5 | 144 | 0.00 | 1.00 | 66.7 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 627.0 | 0.0213 |
| inceptron/fp4 | fp4 | yes | 87.5 | 144 | 0.00 | 1.00 | 77.1 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 838.0 | 0.0186 |
| crusoe/fp8/fast | fp8 | yes | 87.4 | 143 | 0.00 | 1.00 | 72.3 | 100.0 | 54.2 | 100.0 | 100.0 | 0.70 | 0 | 0 | 598.0 | 0.0177 |
| digitalocean | unknown | no | 86.8 | 144 | 0 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 572.5 | 0.0179 |
| fireworks/flex | unknown | no | 86.8 | 144 | 0 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 473.0 | 0.0137 |
| particle-ai/us/fast | unknown | yes | 86.8 | 144 | 0 | 1.00 | 68.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 348.5 | 0.0457 |
| fireworks/spot | unknown | no | 86.7 | 128 | 0 | 1.00 | 68.9 | 100.0 | 47.6 | 100.0 | 100.0 | 11.1 | 0 | 0 | 579.0 | 0.0120 |
| fireworks | unknown | no | 86.1 | 144 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 593.5 | 0.0075 |
| inference-net/fp8 | fp8 | yes | 86.1 | 144 | 0.00 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 415.0 | 0.0036 |
| inference-net/us | fp8 | yes | 86.1 | 144 | 0.00 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 379.5 | 0.0084 |
| doubleword/fp8 | fp8 | yes | 85.4 | 144 | 0 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 510.5 | 0.0138 |
| modal | unknown | no | 85.4 | 144 | 0 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 573.0 | 0.0230 |
| morph/fast | fp8 | yes | 85.4 | 144 | 0 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 339.0 | 0.0503 |
| venice/fp8 | fp8 | no | 85.4 | 144 | 0 | 1.00 | 79.2 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 504.0 | 0.0231 |
| wafer/mxfp4 | mxfp4 | yes | 85.4 | 144 | 0 | 1.00 | 75.0 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 411.0 | 0.0042 |
| deepinfra/fp8 | fp8 | yes | 84.7 | 144 | 0.00 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 444.0 | 0.0086 |
| google-vertex/global | unknown | yes | 84.7 | 144 | 0.00 | 1.00 | 79.2 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 541.5 | 0.0278 |
| morph/fp8 | fp8 | yes | 84.7 | 144 | 0.00 | 1.00 | 77.1 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 414.5 | 0.0059 |
| pareto-inference/fp8 | fp8 | yes | 84.7 | 144 | 0.00 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 976.5 | 0.0070 |
| reka | unknown | no | 84.7 | 144 | 0.00 | 1.00 | 79.2 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 480.5 | 0.0096 |
| baseten | unknown | no | 84.0 | 144 | 0 | 1.00 | 75.0 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 402.0 | 0.0278 |
| cohere/fp8 | fp8 | yes | 84.0 | 144 | 0 | 1.00 | 62.5 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 456.5 | 0.0045 |
| parasail/fp8 | fp8 | yes | 84.0 | 144 | 0 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 371.5 | 0.0272 |
| wafer/us | mxfp4 | yes | 84.0 | 144 | 0 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 403.0 | 0.0047 |
| alibaba | unknown | yes | 83.3 | 144 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 796.0 | 0.0083 |
| ambient/fp4 | fp4 | yes | 83.3 | 144 | 0.00 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 481.5 | 0.0044 |
| deepinfra/fp8/flex | fp8 | yes | 83.3 | 144 | 0.00 | 1.00 | 68.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 724.0 | 0.0069 |
| coreweave/fp8 | fp8 | yes | 82.6 | 144 | 0 | 1.00 | 64.6 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 371.5 | 0.0145 |
| mistral/fp8 | fp8 | yes | 82.6 | 144 | 0 | 1.00 | 66.7 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 597.5 | 0.0278 |
| ionstream | unknown | yes | 81.2 | 144 | 0 | 1.00 | 62.5 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 440.0 | 0.0184 |
| makora/fp8 | fp8 | yes | 81.2 | 144 | 0 | 1.00 | 72.9 | 95.8 | 50.0 | 100.0 | 95.8 | 0.00 | 0 | 0 | 458.5 | 0.0146 |
| modal/fast | unknown | no | 81.2 | 144 | 0 | 1.00 | 70.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 316.0 | 0.0459 |
| primalabs | unknown | yes | 81.2 | 144 | 0 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 424.5 | 0.0222 |
| siliconflow/fp8 | fp8 | no | 81.2 | 144 | 0 | 1.00 | 79.2 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1813.0 | 0.0138 |
| particle-ai/us/flex | unknown | yes | 79.9 | 144 | 0 | 1.00 | 64.6 | 95.8 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 866.5 | 0.0061 |
| river | unknown | yes | 78.5 | 144 | 0 | 1.00 | 75.0 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 733.5 | 0.0112 |
| near-ai | unknown | no | 77.1 | 144 | 0 | 1.00 | 68.8 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2305.0 | 0.0276 |
| tenstorrent/fp8 | fp8 | yes | 76.4 | 144 | 0.00 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 915.5 | 0.0043 |
| nebius/fp4 | fp4 | yes | 75.7 | 144 | 0 | 1.00 | 77.1 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 453.5 | 0.0282 |
| featherless/fp8 | fp8 | yes | 74.3 | 144 | 0 | 1.00 | 68.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 751.0 | 0.0207 |
| pearl-research/fp4 | fp4 | yes | 74.3 | 144 | 0 | 1.00 | 81.2 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 831.5 | 0.0059 |
| baidu/fp8 | fp8 | no | 72.9 | 144 | 0 | 1.00 | 81.2 | 100.0 | 41.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 695.5 | 0.0093 |
| relace/fp4 | fp4 | no | 72.9 | 144 | 0 | 1.00 | 66.7 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 569.5 | 0.0074 |
| streamlake/fp8 | fp8 | no | 68.8 | 144 | 0 | 1.00 | 62.5 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1133.5 | 0.0069 |
| deepseek | unknown | no | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |
| sail-research/fp4 | fp4 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |
| sail-research/fp4/us | fp4 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: sail-research/fp4/us, sail-research/fp4, wafer/us, particle-ai/us/flex, ambient/fp4, cohere/fp8, particle-ai/us, tenstorrent/fp8, morph/fp8, pearl-research/fp4, wafer/mxfp4, pareto-inference/fp8, streamlake/fp8, cloudflare, deepinfra/fp8/flex, relace/fp4, inference-net/us, inference-net/fp8, alibaba, baidu/fp8, deepinfra/fp8, reka, river, fireworks/flex, doubleword/fp8, fireworks/spot, siliconflow/fp8, deepseek, makora/fp8, primeintellect, digitalocean, inceptron/fp4, ionstream, crusoe/fp8, featherless/fp8, primalabs, modal, google-vertex/global, nebius/fp4, coreweave/fp8, near-ai, venice/fp8, mistral/fp8, fireworks, baseten, parasail/fp8, fireworks/us, particle-ai/us/fast, modal/fast, crusoe/fp8/fast, morph/fast, baseten/fast. Prompts with no plurality (excluded from exact match): 0.

## Footer

- Rows: 11808; errors 456; misrouted 0; truncated (finish_reason length) 16; skipped by runtime budget stop 0.
- Prompts kept 144 of 144; dropped for budget: 0 ().
- Estimate before sending: $4.2205; billed: $2.0341; cap $7.75; runtime budget stop: False.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
