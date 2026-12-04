# Bitdepth scorecard 2026-12-04

Run `2026-12-04-live`, source `live`, started 2026-12-04T16:01:45Z, finished 2026-12-04T16:52:03Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseten/fp4 | fp4 | no | 98.6 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 545.0 | 0.0127 |
| groq | unknown | yes | 98.6 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 365.5 | 0.0344 |
| amazon-bedrock/eu-west-1 | unknown | no | 97.9 | 143 | 0 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 1 | 736.5 | 0.0180 |
| cerebras/fp16 | fp16 | yes | 97.9 | 143 | 0 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 293.0 | 0.0376 |
| deepinfra/bf16 | bf16 | yes | 97.9 | 143 | 0 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 2753.5 | 0.0044 |
| nebius/fp4 | fp4 | yes | 97.9 | 143 | 0 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 507.0 | 0.0177 |
| baseten/fp4/us | fp4 | no | 97.2 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 530.5 | 0.0124 |
| near-ai/fp4 | fp4 | yes | 97.2 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 2 | 1438.5 | 0.0038 |
| crusoe/bf16 | bf16 | yes | 96.5 | 143 | 0 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 675.0 | 0.0065 |
| amazon-bedrock | unknown | no | 95.8 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 734.5 | 0.0180 |
| primeintellect/fp4 | fp4 | yes | 95.8 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 1 | 791.0 | 0.0108 |
| akashml/fp4 | fp4 | yes | 95.7 | 139 | 0.00 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 2.80 | 0 | 0 | 2250.0 | 0.0039 |
| digitalocean | unknown | no | 95.1 | 143 | 0 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 1 | 2059.0 | 0.0085 |
| google-vertex/global | unknown | yes | 95.1 | 143 | 0 | 1.00 | 91.7 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 1 | 417.5 | 0.0107 |
| mancer/fp8 | fp8 | yes | 95.1 | 143 | 0 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 1 | 834.5 | 0.0105 |
| parasail/fast | fp4 | yes | 95.1 | 143 | 0 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 494.5 | 0.0192 |
| parasail/fp4 | fp4 | yes | 95.1 | 143 | 0 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 654.5 | 0.0147 |
| coreweave/fp4 | fp4 | yes | 93.7 | 143 | 0 | 1.00 | 100.0 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1378.0 | 0.0040 |
| sambanova | unknown | no | 93.7 | 143 | 0 | 1.00 | 100.0 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 399.5 | 0.0200 |
| venice/int4 | int4 | no | 90.9 | 143 | 0 | 1.00 | 97.9 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 2 | 1830.0 | 0.0040 |
| siliconflow/fp8 | fp8 | no | 65.0 | 143 | 0.00 | 1.00 | 77.1 | 4.20 | 62.5 | 100.0 | 83.3 | 0.00 | 0 | 0 | 1442.5 | 0.0214 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 1.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8/priority | fp8 | yes | 84.8 | 132 | 4.00 | 1.00 | 100.0 | 100.0 | 62.5 | 100.0 | 91.7 | 0.00 | 0 | 0 | 735.0 | 0.0666 |
| venice | unknown | no | 83.3 | 132 | 5.00 | 1.00 | 100.0 | 100.0 | 62.5 | 100.0 | 91.7 | 0.00 | 0 | 0 | 1032.5 | 0.0688 |
| alibaba/fp8/us-east-1 | fp8 | yes | 82.6 | 132 | 1 | 1.00 | 100.0 | 100.0 | 58.3 | 100.0 | 95.8 | 0.00 | 0 | 0 | 2122.5 | 0.1351 |
| relace/fp4 | fp4 | no | 82.6 | 132 | 4 | 1.00 | 100.0 | 100.0 | 62.5 | 100.0 | 95.8 | 0.00 | 0 | 0 | 606.5 | 0.0738 |
| deepinfra/fp8/flex | fp8 | yes | 81.1 | 132 | 5 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1380.0 | 0.0380 |
| alibaba/fp8 | fp8 | yes | 79.5 | 132 | 5 | 1.00 | 100.0 | 100.0 | 62.5 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1997.0 | 0.1280 |
| deepinfra/fp8 | fp8 | yes | 78.8 | 132 | 5.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 95.8 | 0.00 | 0 | 0 | 743.0 | 0.1152 |
| baidu/fp8 | fp8 | no | 75.8 | 132 | 1.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1470.0 | 0.0748 |
| siliconflow/fp8 | fp8 | no | 67.4 | 132 | 3 | 1.00 | 100.0 | 100.0 | 54.2 | 100.0 | 95.8 | 0.00 | 0 | 0 | 2526.5 | 0.0803 |
| azure/us | unknown | no | 57.6 | 132 | 0.00 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1203.0 | 0.1745 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, baidu/fp8, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/fp8/us-east-1, venice, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 12.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseten/fast | unknown | no | 89.8 | 137 | 0.00 | 1.00 | 75.6 | 100.0 | 50.0 | 100.0 | 100.0 | 4.90 | 0 | 0 | 336.0 | 0.0493 |
| fireworks/flex | unknown | no | 88.9 | 144 | 0.00 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 701.5 | 0.0141 |
| wafer/us | mxfp4 | yes | 88.9 | 144 | 0.00 | 1.00 | 79.2 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 672.0 | 0.0048 |
| cloudflare | unknown | yes | 88.2 | 144 | 0 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1149.5 | 0.0070 |
| google-vertex/global | unknown | yes | 88.2 | 144 | 0 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 560.0 | 0.0278 |
| pareto-inference/fp8 | fp8 | yes | 88.2 | 144 | 0 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1007.0 | 0.0070 |
| venice/fp8 | fp8 | no | 88.2 | 144 | 0 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1052.0 | 0.0277 |
| deepinfra/fp8/flex | fp8 | yes | 87.5 | 144 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 691.5 | 0.0069 |
| chutes/fp8 | fp8 | yes | 86.8 | 144 | 0 | 1.00 | 68.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 962.5 | 0.0232 |
| inference-net/fp8 | fp8 | yes | 86.8 | 144 | 0 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 486.0 | 0.0054 |
| morph/fast | fp8 | yes | 86.8 | 144 | 0 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 387.5 | 0.0554 |
| wafer/mxfp4 | mxfp4 | yes | 86.8 | 144 | 0 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 644.5 | 0.0037 |
| inference-net/us | fp8 | yes | 86.1 | 144 | 0.00 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 491.0 | 0.0083 |
| modal | unknown | no | 86.1 | 144 | 0.00 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 709.0 | 0.0234 |
| modal/fast | unknown | no | 86.1 | 144 | 0.00 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 355.0 | 0.0453 |
| particle-ai/us/fast | unknown | yes | 86.1 | 144 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 409.0 | 0.0459 |
| sail-research/fp4/us | fp4 | yes | 85.9 | 142 | 0.00 | 1.00 | 73.9 | 100.0 | 41.7 | 100.0 | 100.0 | 1.40 | 0 | 0 | 1563.5 | 0.0020 |
| ambient/fp4 | fp4 | yes | 85.4 | 144 | 0 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 598.5 | 0.0045 |
| fireworks | unknown | no | 85.4 | 144 | 0 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 754.5 | 0.0178 |
| alibaba | unknown | yes | 84.7 | 144 | 0.00 | 1.00 | 81.2 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 800.0 | 0.0084 |
| coreweave/fp8 | fp8 | yes | 84.7 | 144 | 0.00 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 421.0 | 0.0266 |
| crusoe/fp8 | fp8 | yes | 84.7 | 144 | 0.00 | 1.00 | 81.2 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 730.0 | 0.0198 |
| digitalocean | unknown | no | 84.7 | 144 | 0.00 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 601.5 | 0.0179 |
| fireworks/us | unknown | no | 84.7 | 144 | 0.00 | 1.00 | 68.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 412.0 | 0.0415 |
| makora/fp8 | fp8 | yes | 84.7 | 144 | 0.00 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 95.8 | 0.00 | 0 | 0 | 551.5 | 0.0147 |
| primeintellect | unknown | no | 84.7 | 144 | 0.00 | 1.00 | 70.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 512.5 | 0.0269 |
| relace/fp4 | fp4 | no | 84.7 | 144 | 0.00 | 1.00 | 72.9 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 486.5 | 0.0111 |
| baseten | unknown | no | 84.0 | 144 | 0 | 1.00 | 75.0 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 479.0 | 0.0278 |
| deepinfra/fp8 | fp8 | yes | 84.0 | 144 | 0 | 1.00 | 66.7 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 472.0 | 0.0087 |
| mistral/fp8 | fp8 | yes | 84.0 | 144 | 0 | 1.00 | 70.8 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 664.5 | 0.0279 |
| parasail/fp8 | fp8 | yes | 84.0 | 144 | 0 | 1.00 | 79.2 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 352.0 | 0.0275 |
| reka | unknown | no | 84.0 | 144 | 0 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 598.0 | 0.0097 |
| sail-research/fp4 | fp4 | yes | 84.0 | 144 | 0 | 1.00 | 68.8 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1560.0 | 0.0020 |
| primalabs | unknown | yes | 83.7 | 141 | 0 | 1.00 | 66.7 | 100.0 | 50.0 | 100.0 | 100.0 | 2.10 | 0 | 0 | 489.0 | 0.0200 |
| doubleword/fp8 | fp8 | yes | 83.3 | 144 | 0.00 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 520.0 | 0.0137 |
| morph/fp8 | fp8 | yes | 83.3 | 144 | 0.00 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1061.0 | 0.0065 |
| siliconflow/fp8 | fp8 | no | 83.3 | 144 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1903.5 | 0.0136 |
| cohere/fp8 | fp8 | yes | 82.6 | 144 | 0 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 532.0 | 0.0046 |
| particle-ai/us | unknown | yes | 81.9 | 144 | 0.00 | 1.00 | 70.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 368.5 | 0.0071 |
| inceptron/fp4 | fp4 | yes | 81.2 | 144 | 0 | 1.00 | 68.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 840.0 | 0.0183 |
| fireworks/spot | unknown | no | 80.7 | 83 | 0.00 | 1.00 | 75.0 | 100.0 | 58.3 | 100.0 | 100.0 | 42.4 | 0 | 0 | 763.0 | 0.0064 |
| river | unknown | yes | 80.6 | 144 | 0.00 | 1.00 | 70.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 744.0 | 0.0110 |
| ionstream | unknown | yes | 79.2 | 144 | 0.00 | 1.00 | 68.8 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 550.5 | 0.0183 |
| nebius/fp4 | fp4 | yes | 79.2 | 144 | 0.00 | 1.00 | 81.2 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 496.5 | 0.0281 |
| particle-ai/us/flex | unknown | yes | 79.2 | 144 | 0.00 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 95.8 | 0.00 | 0 | 1 | 1298.5 | 0.0063 |
| tenstorrent/fp8 | fp8 | yes | 79.0 | 143 | 0.00 | 1.00 | 74.5 | 100.0 | 54.2 | 100.0 | 100.0 | 0.70 | 0 | 0 | 845.0 | 0.0048 |
| pearl-research/fp4 | fp4 | yes | 77.1 | 144 | 0 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 861.5 | 0.0059 |
| baidu/fp8 | fp8 | no | 76.4 | 144 | 0.00 | 1.00 | 75.0 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 695.0 | 0.0092 |
| featherless/fp8 | fp8 | yes | 75.0 | 144 | 0.00 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1001.5 | 0.0207 |
| streamlake/fp8 | fp8 | no | 71.5 | 144 | 0 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1390.5 | 0.0083 |
| near-ai | unknown | no | 68.8 | 144 | 0 | 1.00 | 72.9 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1957.0 | 0.0282 |
| deepseek | unknown | no | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: sail-research/fp4/us, sail-research/fp4, wafer/us, particle-ai/us/flex, ambient/fp4, cohere/fp8, particle-ai/us, tenstorrent/fp8, morph/fp8, pearl-research/fp4, wafer/mxfp4, pareto-inference/fp8, cloudflare, deepinfra/fp8/flex, inference-net/us, inference-net/fp8, streamlake/fp8, alibaba, baidu/fp8, deepinfra/fp8, reka, river, relace/fp4, fireworks/flex, doubleword/fp8, fireworks/spot, siliconflow/fp8, deepseek, makora/fp8, digitalocean, inceptron/fp4, ionstream, crusoe/fp8, featherless/fp8, primalabs, modal, chutes/fp8, primeintellect, google-vertex/global, nebius/fp4, coreweave/fp8, near-ai, venice/fp8, mistral/fp8, fireworks, baseten, parasail/fp8, fireworks/us, particle-ai/us/fast, modal/fast, morph/fast, baseten/fast. Prompts with no plurality (excluded from exact match): 0.

## Footer

- Rows: 11952; errors 222; misrouted 0; truncated (finish_reason length) 14; skipped by runtime budget stop 0.
- Prompts kept 144 of 144; dropped for budget: 0 ().
- Estimate before sending: $4.2762; billed: $2.129; cap $7.75; runtime budget stop: False.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
