# Bitdepth scorecard 2026-12-10

Run `2026-12-10-live`, source `live`, started 2026-12-10T01:33:08Z, finished 2026-12-10T01:51:10Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| crusoe/bf16 | bf16 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 1 | 532.0 | 0.0006 |
| sambanova | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 1 | 26006.0 | 0.0020 |
| amazon-bedrock/eu-west-1 | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 1 | 892.0 | 0.0018 |
| cerebras/fp16 | fp16 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 318.0 | 0.0024 |
| deepinfra/bf16 | bf16 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2837.0 | 0.0004 |
| google-vertex/global | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 557.0 | 0.0009 |
| nebius/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 592.0 | 0.0015 |
| primeintellect/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 635.0 | 0.0007 |
| amazon-bedrock | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 477.0 | 0.0014 |
| baseten/fp4/us | fp4 | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 509.0 | 0.0010 |
| coreweave/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 695.0 | 0.0004 |
| digitalocean | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1936.0 | 0.0008 |
| parasail/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 577.0 | 0.0015 |
| baseten/fp4 | fp4 | no | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 462.0 | 0.0011 |
| groq | unknown | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 299.0 | 0.0022 |
| near-ai/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1107.0 | 0.0003 |
| parasail/fast | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 504.0 | 0.0016 |
| siliconflow/fp8 | fp8 | no | 46.7 | 15 | 0.00 | 1.00 | 66.7 | 0.00 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1840.0 | 0.0017 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 0.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| alibaba/fp8 | fp8 | yes | 100.0 | 13 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1543.0 | 0.0060 |
| deepinfra/fp8/priority | fp8 | yes | 92.3 | 13 | 3 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 847.0 | 0.0055 |
| alibaba/fp8/us-east-1 | fp8 | yes | 84.6 | 13 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1770.0 | 0.0066 |
| azure/us | unknown | no | 84.6 | 13 | 4.50 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1089.0 | 0.0084 |
| deepinfra/fp8 | fp8 | yes | 84.6 | 13 | 9.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 897.0 | 0.0050 |
| deepinfra/fp8/flex | fp8 | yes | 84.6 | 13 | 4.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1332.0 | 0.0035 |
| relace/fp4 | fp4 | no | 84.6 | 13 | 4.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 617.0 | 0.0027 |
| siliconflow/fp8 | fp8 | no | 84.6 | 13 | 7.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3110.0 | 0.0038 |
| baidu/fp8 | fp8 | no | 76.9 | 13 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1228.0 | 0.0025 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, baidu/fp8, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/fp8/us-east-1, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 2.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cloudflare | unknown | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1022.0 | 0.0003 |
| cohere/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 418.0 | 0.0002 |
| coreweave/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 364.0 | 0.0010 |
| crusoe/fp8/fast | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 417.0 | 0.0016 |
| deepinfra/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 480.0 | 0.0004 |
| digitalocean | unknown | no | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 474.0 | 0.0006 |
| fireworks | unknown | no | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 781.0 | 0.0004 |
| fireworks/flex | unknown | no | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 640.0 | 0.0007 |
| fireworks/spot | unknown | no | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 950.0 | 0.0007 |
| fireworks/spot/flex | unknown | no | 100.0 | 2 | n/a | 1.00 | n/a | n/a | 100.0 | n/a | 100.0 | 86.7 | 0 | 0 | 611.0 | 0.0000 |
| fireworks/us | unknown | no | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 348.0 | 0.0006 |
| fireworks/us/spot | unknown | no | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 367.0 | 0.0010 |
| makora/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 272.0 | 0.0007 |
| mistral/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 684.0 | 0.0014 |
| morph/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 585.0 | 0.0004 |
| parasail/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 344.0 | 0.0010 |
| pareto-inference/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1267.0 | 0.0007 |
| particle-ai/us | unknown | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 368.0 | 0.0005 |
| primalabs | unknown | yes | 100.0 | 14 | n/a | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 622.0 | 0.0012 |
| primeintellect | unknown | no | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 372.0 | 0.0006 |
| river | unknown | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 745.0 | 0.0005 |
| sail-research/fp4 | fp4 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 5051.0 | 0.0001 |
| sail-research/fp4/us | fp4 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3725.0 | 0.0001 |
| siliconflow/fp8 | fp8 | no | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3075.0 | 0.0007 |
| venice/fp8 | fp8 | no | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 449.0 | 0.0008 |
| ambient/fp4 | fp4 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 637.0 | 0.0002 |
| baseten | unknown | no | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 596.0 | 0.0013 |
| baseten/fast | unknown | no | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 215.0 | 0.0027 |
| crusoe/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 489.0 | 0.0010 |
| doubleword/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 517.0 | 0.0007 |
| featherless/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 780.0 | 0.0010 |
| google-vertex/global | unknown | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 588.0 | 0.0014 |
| inceptron/fp4 | fp4 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 371.0 | 0.0006 |
| inference-net/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 319.0 | 0.0004 |
| inference-net/us | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 400.0 | 0.0004 |
| modal | unknown | no | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 981.0 | 0.0011 |
| morph/fast | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 251.0 | 0.0027 |
| nebius/fp4 | fp4 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 515.0 | 0.0014 |
| reka | unknown | no | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 409.0 | 0.0005 |
| stepfun/fp8 | fp8 | no | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 619.0 | 0.0005 |
| tenstorrent/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 842.0 | 0.0002 |
| wafer/mxfp4 | mxfp4 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 273.0 | 0.0003 |
| wafer/us | mxfp4 | yes | 92.9 | 14 | 13 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 341.0 | 0.0003 |
| alibaba | unknown | yes | 85.7 | 14 | 2.50 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 710.0 | 0.0008 |
| deepinfra/fp8/flex | fp8 | yes | 85.7 | 14 | 0.00 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 885.0 | 0.0002 |
| ionstream | unknown | yes | 85.7 | 14 | 6.50 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 322.0 | 0.0007 |
| modal/fast | unknown | no | 85.7 | 14 | 2.50 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 305.0 | 0.0022 |
| near-ai | unknown | no | 85.7 | 14 | 0.00 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2124.0 | 0.0015 |
| particle-ai/us/fast | unknown | yes | 85.7 | 14 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 275.0 | 0.0027 |
| particle-ai/us/flex | unknown | yes | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 453.0 | 0.0004 |
| relace/fp4 | fp4 | no | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 608.0 | 0.0004 |
| streamlake/fp8 | fp8 | no | 85.7 | 14 | 0.00 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1587.0 | 0.0005 |
| baidu/fp8 | fp8 | no | 78.6 | 14 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 658.0 | 0.0005 |
| pearl-research/fp4 | fp4 | yes | 78.6 | 14 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 832.0 | 0.0003 |
| deepseek | unknown | no | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: sail-research/fp4/us, sail-research/fp4, wafer/us, particle-ai/us/flex, ambient/fp4, cohere/fp8, pearl-research/fp4, particle-ai/us, tenstorrent/fp8, morph/fp8, wafer/mxfp4, fireworks/spot/flex, cloudflare, deepinfra/fp8/flex, relace/fp4, inference-net/us, inference-net/fp8, baidu/fp8, deepinfra/fp8, reka, stepfun/fp8, streamlake/fp8, river, fireworks/flex, pareto-inference/fp8, doubleword/fp8, fireworks/spot, siliconflow/fp8, makora/fp8, alibaba, venice/fp8, inceptron/fp4, primeintellect, digitalocean, ionstream, crusoe/fp8, fireworks/us/spot, featherless/fp8, primalabs, modal, google-vertex/global, nebius/fp4, coreweave/fp8, near-ai, mistral/fp8, fireworks, baseten, parasail/fp8, deepseek, fireworks/us, modal/fast, crusoe/fp8/fast, particle-ai/us/fast, morph/fast, baseten/fast. Prompts with no plurality (excluded from exact match): 1.

## mistral-large-4-0 (`mistralai/mistral-large-4-0`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mistral/zdr | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 33.3 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 2 | 4176.0 | 0.0099 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: mistral/zdr. Prompts with no plurality (excluded from exact match): 0.

## glm-5.3-flash (`z-ai/glm-5.3-flash`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseten/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 695.0 | 0.0008 |
| cohere/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 364.0 | 0.0006 |
| coreweave/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 551.0 | 0.0006 |
| darkbloom/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1545.0 | 0.0003 |
| deepinfra/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 667.0 | 0.0007 |
| doubleword/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1039.0 | 0.0007 |
| fireworks | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 456.0 | 0.0002 |
| fireworks/flex | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 22259.0 | 0.0004 |
| fireworks/spot | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 465.0 | 0.0004 |
| fireworks/us | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 377.0 | 0.0003 |
| fireworks/us/spot | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 325.0 | 0.0006 |
| friendli/zdr | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 356.0 | 0.0007 |
| inceptron/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 556.0 | 0.0007 |
| inference-net/us | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 402.0 | 0.0006 |
| mistral/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 632.0 | 0.0007 |
| modal/fp4 | fp4 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 428.0 | 0.0008 |
| modelrun/fp4 | fp4 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 468.0 | 0.0007 |
| near-ai/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1659.0 | 0.0005 |
| nebius/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 713.0 | 0.0008 |
| parasail/fast | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 373.0 | 0.0010 |
| parasail/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 487.0 | 0.0008 |
| pareto-inference/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3641.0 | 0.0003 |
| particle-ai/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 338.0 | 0.0007 |
| particle-ai/nvfp4/fast | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 340.0 | 0.0020 |
| reka | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 310.0 | 0.0011 |
| relace/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 593.0 | 0.0002 |
| river | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 911.0 | 0.0006 |
| sail-research/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1494.0 | 0.0008 |
| sail-research/us | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1294.0 | 0.0009 |
| venice | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1046.0 | 0.0008 |
| z-ai/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1605.0 | 0.0007 |
| baidu/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 16532.0 | 0.0014 |
| crusoe/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 796.0 | 0.0006 |
| inference-net/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 354.0 | 0.0006 |
| makora/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 373.0 | 0.0006 |
| wafer/nvfp4 | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 427.0 | 0.0004 |
| digitalocean | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 506.0 | 0.0006 |
| siliconflow/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1581.0 | 0.0005 |
| wafer/us | nvfp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 436.0 | 0.0002 |
| kt | unknown | no | 80.0 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 625.0 | 0.0006 |
| fireworks/spot/flex | unknown | no | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, fireworks/spot/flex, wafer/us, pareto-inference/nvfp4, darkbloom/fp4, wafer/nvfp4, fireworks/spot, fireworks/flex, near-ai/fp8, siliconflow/fp8, cohere/nvfp4, particle-ai/nvfp4, fireworks/us/spot, digitalocean, kt, coreweave/nvfp4, river, crusoe/fp4, makora/fp4, inference-net/us, inference-net/fp4, modelrun/fp4, baidu/fp8, doubleword/fp4, mistral/fp8, nebius/fp4, modal/fp4, inceptron/fp8, fireworks, friendli/zdr, parasail/fp8, baseten/fp8, venice, deepinfra/fp4, z-ai/fp8, sail-research/us, sail-research/fp4, parasail/fast, fireworks/us, reka, particle-ai/nvfp4/fast. Prompts with no plurality (excluded from exact match): 0.

## gemma-4-31b-it (`google/gemma-4-31b-it`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| crusoe | unknown | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 406.0 | 0.0006 |
| deepinfra/fp8/priority | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 463.0 | 0.0013 |
| makora/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 413.0 | 0.0006 |
| open-inference/bf16 | bf16 | yes | 100.0 | 11 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 26.7 | 0 | 0 | 837.0 | 0.0003 |
| parasail/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 619.0 | 0.0007 |
| deepinfra/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 801.0 | 0.0008 |
| deepinfra/fp8/flex | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1383.0 | 0.0007 |
| friendli/zdr | unknown | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 444.0 | 0.0006 |
| sambanova | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 19731.0 | 0.0018 |
| chutes/fp4 | fp4 | yes | 86.7 | 15 | 6.50 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1878.0 | 0.0005 |
| coreweave/fp4 | fp4 | yes | 86.7 | 15 | 6.50 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 533.0 | 0.0005 |
| modal | unknown | no | 86.7 | 15 | 6.50 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 453.0 | 0.0011 |
| nextbit/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 437.0 | 0.0006 |
| primeintellect/fp8 | fp8 | yes | 86.7 | 15 | 6.50 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 759.0 | 0.0008 |
| siliconflow/fp8 | fp8 | no | 86.7 | 15 | 6.50 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 886.0 | 0.0029 |
| deepinfra/turbo | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 380.0 | 0.0007 |
| akashml/fp4 | fp4 | yes | 73.3 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 667.0 | 0.0008 |
| kt | unknown | no | 66.7 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 550.0 | 0.0005 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: open-inference/bf16, kt, coreweave/fp4, chutes/fp4, makora/fp8, nextbit/fp4, deepinfra/turbo, crusoe, friendli/zdr, parasail/fp8, deepinfra/fp8/flex, primeintellect/fp8, akashml/fp4, deepinfra/fp8, deepinfra/fp8/priority, modal, sambanova, siliconflow/fp8. Prompts with no plurality (excluded from exact match): 0.

## mimo-v2.6-pro (`xiaomi/mimo-v2.6-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 728.0 | 0.0017 |
| primalabs/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 479.0 | 0.0112 |
| xiaomi/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1265.0 | 0.0016 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: deepinfra/fp8, xiaomi/fp8, primalabs/fp8. Prompts with no plurality (excluded from exact match): 0.

## Footer

- Rows: 2175; errors 47; misrouted 0; truncated (finish_reason length) 10; skipped by runtime budget stop 0.
- Prompts kept 15 of 15; dropped for budget: 0 ().
- Estimate before sending: $0.421; billed: $0.1755; cap $2.0; runtime budget stop: False.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
