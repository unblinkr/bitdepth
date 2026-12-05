# Bitdepth scorecard 2026-12-05

Run `2026-12-05-live`, source `live`, started 2026-12-05T16:25:21Z, finished 2026-12-05T18:45:05Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/bf16 | bf16 | yes | 99.3 | 143 | 0 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1927.0 | 0.0047 |
| cerebras/fp16 | fp16 | yes | 97.9 | 143 | 0 | 1.00 | 100.0 | 100.0 | 95.8 | 100.0 | 100.0 | 0.00 | 0 | 1 | 273.5 | 0.0382 |
| groq | unknown | yes | 97.9 | 143 | 0 | 1.00 | 97.9 | 100.0 | 83.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 312.0 | 0.0345 |
| digitalocean | unknown | no | 97.2 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 87.5 | 100.0 | 100.0 | 0.00 | 0 | 1 | 2123.0 | 0.0082 |
| baseten/fp4/us | fp4 | no | 96.5 | 143 | 0 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 490.5 | 0.0127 |
| crusoe/bf16 | bf16 | yes | 96.5 | 143 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 508.0 | 0.0066 |
| primeintellect/fp4 | fp4 | yes | 95.8 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 624.0 | 0.0109 |
| baseten/fp4 | fp4 | no | 95.1 | 143 | 0 | 1.00 | 97.9 | 100.0 | 70.8 | 100.0 | 100.0 | 0.00 | 0 | 2 | 498.5 | 0.0131 |
| parasail/fp4 | fp4 | yes | 95.1 | 143 | 0 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 1 | 637.0 | 0.0151 |
| sambanova | unknown | no | 95.1 | 142 | 0 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.70 | 0 | 0 | 500.0 | 0.0203 |
| amazon-bedrock/eu-west-1 | unknown | no | 93.7 | 143 | 0 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 533.0 | 0.0213 |
| near-ai/fp4 | fp4 | yes | 93.7 | 143 | 0 | 1.00 | 97.9 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 970.5 | 0.0037 |
| akashml/fp4 | fp4 | yes | 93.0 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1468.0 | 0.0043 |
| amazon-bedrock | unknown | no | 93.0 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 335.5 | 0.0180 |
| coreweave/fp4 | fp4 | yes | 93.0 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1070.0 | 0.0040 |
| nebius/fp4 | fp4 | yes | 93.0 | 143 | 0.00 | 1.00 | 100.0 | 100.0 | 75.0 | 95.8 | 100.0 | 0.00 | 0 | 0 | 452.5 | 0.0176 |
| google-vertex/global | unknown | yes | 92.3 | 143 | 0 | 1.00 | 89.6 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 442.5 | 0.0107 |
| parasail/fast | fp4 | yes | 92.3 | 143 | 0 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 514.0 | 0.0195 |
| venice/int4 | int4 | no | 92.3 | 143 | 0 | 1.00 | 91.7 | 100.0 | 79.2 | 100.0 | 100.0 | 0.00 | 0 | 3 | 1621.5 | 0.0041 |
| siliconflow/fp8 | fp8 | no | 69.2 | 143 | 0.00 | 1.00 | 79.2 | 20.8 | 75.0 | 100.0 | 79.2 | 0.00 | 0 | 0 | 1729.0 | 0.0216 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 1.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| alibaba/fp8/us-east-1 | fp8 | yes | 84.7 | 131 | 6.50 | 1.00 | 100.0 | 100.0 | 70.8 | 100.0 | 95.8 | 0.00 | 0 | 0 | 2100.0 | 0.1366 |
| relace/fp4 | fp4 | no | 82.4 | 131 | 4 | 1.00 | 100.0 | 100.0 | 70.8 | 100.0 | 95.8 | 0.00 | 0 | 0 | 930.5 | 0.0788 |
| alibaba/fp8 | fp8 | yes | 81.7 | 131 | 5.00 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 95.8 | 0.00 | 0 | 0 | 2020.0 | 0.1267 |
| deepinfra/fp8 | fp8 | yes | 79.4 | 131 | 4 | 1.00 | 100.0 | 100.0 | 75.0 | 100.0 | 95.8 | 0.00 | 0 | 0 | 872.5 | 0.1175 |
| deepinfra/fp8/flex | fp8 | yes | 79.4 | 131 | 5 | 1.00 | 100.0 | 100.0 | 62.5 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1574.0 | 0.0404 |
| baidu/fp8 | fp8 | no | 78.6 | 131 | 5.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1739.0 | 0.0227 |
| deepinfra/fp8/priority | fp8 | yes | 78.6 | 131 | 6.50 | 1.00 | 100.0 | 100.0 | 58.3 | 100.0 | 95.8 | 0.00 | 0 | 0 | 953.5 | 0.0668 |
| venice | unknown | no | 77.1 | 131 | 7.00 | 1.00 | 100.0 | 100.0 | 54.2 | 100.0 | 95.8 | 0.00 | 0 | 0 | 1248.0 | 0.0692 |
| siliconflow/fp8 | fp8 | no | 68.7 | 131 | 3 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 95.8 | 0.00 | 0 | 0 | 2335.0 | 0.0804 |
| azure/us | unknown | no | 60.3 | 131 | 1.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 95.8 | 0.00 | 0 | 0 | 963.5 | 0.1727 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: baidu/fp8, relace/fp4, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/fp8/us-east-1, venice, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 13.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cloudflare | unknown | yes | 90.1 | 142 | 0.00 | 1.00 | 66.7 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1005.5 | 0.0069 |
| fireworks/flex | unknown | no | 88.7 | 142 | 0.00 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 965.5 | 0.0138 |
| ambient/fp4 | fp4 | yes | 88.0 | 142 | 0 | 1.00 | 77.1 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 538.0 | 0.0045 |
| fireworks/us | unknown | no | 88.0 | 142 | 0 | 1.00 | 75.0 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 342.0 | 0.0410 |
| alibaba | unknown | yes | 87.3 | 142 | 0.00 | 1.00 | 68.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 781.0 | 0.0083 |
| baseten/fast | unknown | no | 87.3 | 142 | 0.00 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 315.5 | 0.0552 |
| cohere/fp8 | fp8 | yes | 87.3 | 142 | 0.00 | 1.00 | 64.6 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 436.0 | 0.0045 |
| inference-net/us | fp8 | yes | 87.3 | 142 | 0.00 | 1.00 | 68.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 420.5 | 0.0085 |
| parasail/fp8 | fp8 | yes | 87.3 | 142 | 0.00 | 1.00 | 70.8 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 351.5 | 0.0275 |
| primeintellect | unknown | no | 87.3 | 142 | 0.00 | 1.00 | 66.7 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 435.5 | 0.0175 |
| crusoe/fp8 | fp8 | yes | 86.6 | 142 | 0 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 588.0 | 0.0195 |
| deepinfra/fp8 | fp8 | yes | 86.6 | 142 | 0 | 1.00 | 66.7 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 407.0 | 0.0086 |
| digitalocean | unknown | no | 86.6 | 142 | 0 | 1.00 | 72.9 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 577.0 | 0.0180 |
| modal | unknown | no | 86.6 | 142 | 0 | 1.00 | 77.1 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 574.5 | 0.0231 |
| relace/fp4 | fp4 | no | 86.6 | 142 | 0 | 1.00 | 77.1 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 447.0 | 0.0112 |
| inceptron/fp4 | fp4 | yes | 86.5 | 141 | 0 | 1.00 | 66.7 | 100.0 | 56.5 | 100.0 | 100.0 | 0.70 | 0 | 0 | 793.0 | 0.0182 |
| particle-ai/us/fast | unknown | yes | 85.9 | 142 | 0.00 | 1.00 | 77.1 | 100.0 | 62.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 353.0 | 0.0466 |
| wafer/us | mxfp4 | yes | 85.9 | 142 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 395.0 | 0.0048 |
| coreweave/fp8 | fp8 | yes | 85.2 | 142 | 0 | 1.00 | 64.6 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 382.5 | 0.0276 |
| doubleword/fp8 | fp8 | yes | 85.2 | 142 | 0 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 493.0 | 0.0139 |
| morph/fast | fp8 | yes | 85.2 | 142 | 0 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 356.5 | 0.0548 |
| wafer/mxfp4 | mxfp4 | yes | 85.2 | 142 | 0 | 1.00 | 81.2 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 388.0 | 0.0035 |
| makora/fp8 | fp8 | yes | 84.5 | 142 | 0.00 | 1.00 | 70.8 | 100.0 | 54.2 | 100.0 | 95.8 | 0.00 | 0 | 0 | 416.0 | 0.0147 |
| modal/fast | unknown | no | 84.5 | 142 | 0.00 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 310.0 | 0.0461 |
| morph/fp8 | fp8 | yes | 84.5 | 142 | 0.00 | 1.00 | 75.0 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 390.5 | 0.0057 |
| particle-ai/us | unknown | yes | 84.5 | 142 | 0.00 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 339.5 | 0.0073 |
| particle-ai/us/flex | unknown | yes | 84.5 | 142 | 0.00 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1360.5 | 0.0060 |
| reka | unknown | no | 84.5 | 142 | 0.00 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 600.0 | 0.0095 |
| deepinfra/fp8/flex | fp8 | yes | 83.8 | 142 | 0 | 1.00 | 62.5 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 630.0 | 0.0069 |
| inference-net/fp8 | fp8 | yes | 83.8 | 142 | 0 | 1.00 | 72.9 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 404.0 | 0.0083 |
| mistral/fp8 | fp8 | yes | 83.8 | 142 | 0 | 1.00 | 70.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 657.0 | 0.0279 |
| pareto-inference/fp8 | fp8 | yes | 83.8 | 142 | 0 | 1.00 | 77.1 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 981.5 | 0.0071 |
| primalabs | unknown | yes | 83.7 | 141 | 0 | 1.00 | 72.9 | 100.0 | 54.2 | 100.0 | 100.0 | 0.70 | 0 | 0 | 445.0 | 0.0220 |
| ionstream | unknown | yes | 83.1 | 142 | 0.00 | 1.00 | 66.7 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 519.0 | 0.0185 |
| venice/fp8 | fp8 | no | 83.1 | 142 | 0.00 | 1.00 | 83.3 | 100.0 | 45.8 | 100.0 | 100.0 | 0.00 | 0 | 0 | 511.5 | 0.0279 |
| baseten | unknown | no | 82.4 | 142 | 0 | 1.00 | 77.1 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 412.5 | 0.0298 |
| fireworks | unknown | no | 82.4 | 142 | 0 | 1.00 | 79.2 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 554.0 | 0.0046 |
| siliconflow/fp8 | fp8 | no | 80.3 | 142 | 0.00 | 1.00 | 77.1 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1855.0 | 0.0137 |
| fireworks/spot | unknown | no | 79.9 | 139 | 0.00 | 1.00 | 75.6 | 100.0 | 58.3 | 100.0 | 100.0 | 2.10 | 0 | 0 | 542.0 | 0.0138 |
| google-vertex/global | unknown | yes | 78.9 | 142 | 0.00 | 1.00 | 72.9 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 562.0 | 0.0279 |
| river | unknown | yes | 78.9 | 142 | 0.00 | 1.00 | 70.8 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 690.0 | 0.0111 |
| tenstorrent/fp8 | fp8 | yes | 78.9 | 142 | 0.00 | 1.00 | 77.1 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 978.5 | 0.0049 |
| nebius/fp4 | fp4 | yes | 77.3 | 141 | 0.00 | 1.00 | 83.3 | 100.0 | 52.2 | 100.0 | 100.0 | 0.70 | 0 | 0 | 484.0 | 0.0284 |
| baidu/fp8 | fp8 | no | 76.8 | 142 | 0 | 1.00 | 77.1 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 760.5 | 0.0092 |
| pearl-research/fp4 | fp4 | yes | 76.1 | 142 | 0.00 | 1.00 | 70.8 | 100.0 | 62.5 | 100.0 | 100.0 | 0.00 | 0 | 0 | 836.5 | 0.0058 |
| featherless/fp8 | fp8 | yes | 74.6 | 142 | 0.00 | 1.00 | 68.8 | 100.0 | 54.2 | 100.0 | 100.0 | 0.00 | 0 | 0 | 839.5 | 0.0206 |
| near-ai | unknown | no | 71.8 | 142 | 0.00 | 1.00 | 70.8 | 100.0 | 58.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2055.0 | 0.0276 |
| streamlake/fp8 | fp8 | no | 66.9 | 142 | 0 | 1.00 | 66.7 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1179.5 | 0.0070 |
| deepseek | unknown | no | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |
| sail-research/fp4 | fp4 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |
| sail-research/fp4/us | fp4 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: sail-research/fp4/us, sail-research/fp4, wafer/us, particle-ai/us/flex, ambient/fp4, cohere/fp8, particle-ai/us, tenstorrent/fp8, morph/fp8, pearl-research/fp4, wafer/mxfp4, pareto-inference/fp8, streamlake/fp8, cloudflare, deepinfra/fp8/flex, inference-net/us, inference-net/fp8, alibaba, baidu/fp8, deepinfra/fp8, reka, river, relace/fp4, fireworks/flex, doubleword/fp8, fireworks/spot, siliconflow/fp8, deepseek, makora/fp8, primeintellect, digitalocean, inceptron/fp4, ionstream, crusoe/fp8, featherless/fp8, primalabs, modal, google-vertex/global, nebius/fp4, coreweave/fp8, near-ai, venice/fp8, mistral/fp8, fireworks, baseten, parasail/fp8, fireworks/us, particle-ai/us/fast, modal/fast, morph/fast, baseten/fast. Prompts with no plurality (excluded from exact match): 2.

## Footer

- Rows: 11664; errors 439; misrouted 0; truncated (finish_reason length) 13; skipped by runtime budget stop 0.
- Prompts kept 144 of 144; dropped for budget: 0 ().
- Estimate before sending: $4.1179; billed: $2.0506; cap $7.75; runtime budget stop: False.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
