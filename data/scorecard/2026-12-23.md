# Bitdepth scorecard 2026-12-23

Run `2026-12-23-live`, source `live`, started 2026-12-23T14:57:07Z, finished 2026-12-23T15:12:20Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseten/fp4 | fp4 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 467.0 | 0.0014 |
| cerebras/fp16 | fp16 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 279.0 | 0.0026 |
| deepinfra/bf16 | bf16 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 2588.0 | 0.0004 |
| amazon-bedrock | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 705.0 | 0.0017 |
| baseten/fp4/us | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 442.0 | 0.0013 |
| crusoe/bf16 | bf16 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 503.0 | 0.0005 |
| digitalocean | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1502.0 | 0.0007 |
| groq | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 316.0 | 0.0022 |
| near-ai/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1059.0 | 0.0003 |
| parasail/fast | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 523.0 | 0.0016 |
| parasail/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 643.0 | 0.0015 |
| primeintellect/fp4 | fp4 | yes | 92.9 | 14 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 6.70 | 0 | 0 | 714.0 | 0.0006 |
| amazon-bedrock/eu-west-1 | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 779.0 | 0.0015 |
| coreweave/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1846.0 | 0.0004 |
| google-vertex/global | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 456.0 | 0.0007 |
| nebius/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 599.0 | 0.0012 |
| sambanova | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 616.0 | 0.0020 |
| siliconflow/fp8 | fp8 | no | 46.7 | 15 | 0.00 | 1.00 | 0.00 | 0.00 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1446.0 | 0.0016 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 0.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baidu/fp8 | fp8 | no | 92.3 | 13 | 10 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1083.0 | 0.0040 |
| deepinfra/fp8 | fp8 | yes | 92.3 | 13 | 8 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1599.0 | 0.0058 |
| deepinfra/fp8/flex | fp8 | yes | 92.3 | 13 | 10 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1691.0 | 0.0037 |
| azure/us | unknown | no | 84.6 | 13 | 4.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1540.0 | 0.0084 |
| deepinfra/fp8/priority | fp8 | yes | 84.6 | 13 | 24.0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 945.0 | 0.0059 |
| relace/fp4 | fp4 | no | 84.6 | 13 | 11.0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1005.0 | 0.0037 |
| streamlake/fp8 | fp8 | no | 84.6 | 13 | 4.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1828.0 | 0.0020 |
| alibaba/fp8 | fp8 | yes | 53.8 | 13 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1770.0 | 0.0065 |
| alibaba/fp8/us-east-1 | fp8 | yes | 53.8 | 13 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1873.0 | 0.0068 |
| siliconflow/fp8 | fp8 | no | 53.8 | 13 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2314.0 | 0.0039 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, baidu/fp8, streamlake/fp8, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/fp8/us-east-1, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 2.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| crusoe/fp8/fast | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 492.0 | 0.0015 |
| digitalocean | unknown | no | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 482.0 | 0.0009 |
| fireworks | unknown | no | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 420.0 | 0.0003 |
| fireworks/flex | unknown | no | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 420.0 | 0.0002 |
| fireworks/spot | unknown | no | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 402.0 | 0.0002 |
| fireworks/spot/flex | unknown | no | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 425.0 | 0.0003 |
| fireworks/us | unknown | no | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 402.0 | 0.0006 |
| fireworks/us/spot | unknown | no | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 430.0 | 0.0010 |
| google-vertex/global | unknown | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 448.0 | 0.0013 |
| makora/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 390.0 | 0.0007 |
| modal | unknown | no | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 617.0 | 0.0012 |
| anyscale | unknown | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 579.0 | 0.0006 |
| baseten | unknown | no | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 421.0 | 0.0014 |
| baseten/fast | unknown | no | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 276.0 | 0.0027 |
| baseten/us | unknown | no | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 493.0 | 0.0017 |
| cloudflare | unknown | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 881.0 | 0.0003 |
| coreweave/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 399.0 | 0.0008 |
| crusoe/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 512.0 | 0.0012 |
| deepinfra/fp8/flex | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1563.0 | 0.0003 |
| doubleword/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 491.0 | 0.0005 |
| inference-net/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 376.0 | 0.0003 |
| inference-net/us | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 385.0 | 0.0004 |
| mistral/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 633.0 | 0.0013 |
| modal/fast | unknown | no | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 389.0 | 0.0022 |
| parasail/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 422.0 | 0.0013 |
| primeintellect | unknown | no | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 561.0 | 0.0007 |
| river | unknown | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 660.0 | 0.0005 |
| sail-research/fp4/us | fp4 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 623.0 | 0.0004 |
| venice/fp8 | fp8 | no | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 542.0 | 0.0006 |
| wafer/mxfp4 | mxfp4 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 367.0 | 0.0004 |
| wafer/us | mxfp4 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 358.0 | 0.0003 |
| alibaba | unknown | yes | 85.7 | 14 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 807.0 | 0.0004 |
| ambient/fp4 | fp4 | yes | 85.7 | 14 | 0.00 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 951.0 | 0.0003 |
| baidu/fp8 | fp8 | no | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2034.0 | 0.0004 |
| cohere/fp8 | fp8 | yes | 85.7 | 14 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 826.0 | 0.0001 |
| confidential-ai/fp8 | fp8 | yes | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 857.0 | 0.0011 |
| deepinfra/fp8 | fp8 | yes | 85.7 | 14 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 432.0 | 0.0004 |
| fireworks/ultrafast | unknown | no | 85.7 | 14 | 4.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 66.7 | 0.00 | 0 | 0 | 431.0 | 0.0054 |
| hyperbolic/fp8 | fp8 | no | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 740.0 | 0.0003 |
| inceptron/fp4 | fp4 | yes | 85.7 | 14 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 489.0 | 0.0011 |
| modelrun/fp4 | fp4 | no | 85.7 | 14 | 0.00 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 629.0 | 0.0003 |
| near-ai | unknown | no | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2339.0 | 0.0015 |
| nebius/fp4 | fp4 | yes | 85.7 | 14 | 0.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 575.0 | 0.0017 |
| particle-ai/fp8 | fp8 | yes | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 404.0 | 0.0005 |
| particle-ai/fp8/fast | fp8 | yes | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 369.0 | 0.0029 |
| pearl-research/fp4 | fp4 | yes | 85.7 | 14 | 0.00 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 936.0 | 0.0003 |
| relace | unknown | no | 85.7 | 14 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 681.0 | 0.0004 |
| sail-research/fp4 | fp4 | yes | 85.7 | 14 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 659.0 | 0.0004 |
| siliconflow/fp8 | fp8 | no | 85.7 | 14 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1617.0 | 0.0007 |
| stepfun/fp8 | fp8 | no | 85.7 | 14 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 605.0 | 0.0003 |
| streamlake/fp8 | fp8 | no | 85.7 | 14 | 0.00 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2813.0 | 0.0004 |
| tenstorrent/fp8 | fp8 | yes | 85.7 | 14 | 0.00 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1259.0 | 0.0002 |
| inworld/us | unknown | yes | 78.6 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 473.0 | 0.0004 |
| reka | unknown | no | 78.6 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 407.0 | 0.0005 |
| relace/prime | unknown | no | 78.6 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 792.0 | 0.0003 |
| mistral/contributor | fp8 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/prime, wafer/us, ambient/fp4, cohere/fp8, pearl-research/fp4, particle-ai/fp8, tenstorrent/fp8, modelrun/fp4, wafer/mxfp4, hyperbolic/fp8, inference-net/us, inference-net/fp8, fireworks/spot/flex, stepfun/fp8, cloudflare, deepinfra/fp8/flex, sail-research/fp4/us, sail-research/fp4, streamlake/fp8, alibaba, baidu/fp8, deepinfra/fp8, relace, reka, doubleword/fp8, river, venice/fp8, primeintellect, anyscale, fireworks/flex, fireworks/spot, siliconflow/fp8, makora/fp8, inworld/us, digitalocean, confidential-ai/fp8, crusoe/fp8, fireworks/us/spot, mistral/contributor, modal, inceptron/fp4, coreweave/fp8, google-vertex/global, nebius/fp4, near-ai, mistral/fp8, fireworks, parasail/fp8, baseten/us, baseten, fireworks/us, modal/fast, crusoe/fp8/fast, particle-ai/fp8/fast, baseten/fast, fireworks/ultrafast. Prompts with no plurality (excluded from exact match): 1.

## mistral-large-4-0 (`mistralai/mistral-large-4-0`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mistral/zdr | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 33.3 | 100.0 | 100.0 | 66.7 | 0.00 | 0 | 2 | 2483.0 | 0.0094 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: mistral/zdr. Prompts with no plurality (excluded from exact match): 0.

## glm-5.3-flash (`z-ai/glm-5.3-flash`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baidu/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2456.0 | 0.0007 |
| baseten/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 496.0 | 0.0010 |
| coreweave/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 491.0 | 0.0006 |
| deepinfra/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 627.0 | 0.0007 |
| dekallm | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 961.0 | 0.0006 |
| fireworks | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1235.0 | 0.0005 |
| fireworks/flex | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1431.0 | 0.0003 |
| fireworks/spot | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1971.0 | 0.0002 |
| fireworks/spot/flex | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 4098.0 | 0.0002 |
| fireworks/us | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1032.0 | 0.0006 |
| fireworks/us/spot | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1194.0 | 0.0005 |
| friendli | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 466.0 | 0.0007 |
| hyperbolic/zdr/bf16 | bf16 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 743.0 | 0.0006 |
| inceptron/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 446.0 | 0.0008 |
| inference-net/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 555.0 | 0.0004 |
| inworld/us | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 643.0 | 0.0006 |
| makora/fp4 | fp4 | yes | 100.0 | 13 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 13.3 | 0 | 0 | 2167.0 | 0.0008 |
| mistral/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 625.0 | 0.0008 |
| modal/fp4 | fp4 | no | 100.0 | 6 | n/a | 1.00 | 100.0 | n/a | 100.0 | 100.0 | 100.0 | 60.0 | 0 | 0 | 478.5 | 0.0003 |
| modelrun/fp4 | fp4 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 542.0 | 0.0007 |
| near-ai/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1201.0 | 0.0005 |
| nebius/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 689.0 | 0.0008 |
| parasail/fast | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 417.0 | 0.0009 |
| parasail/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 478.0 | 0.0007 |
| particle-ai/nvfp4/fast | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 320.0 | 0.0020 |
| particle-ai/nvfp4/us | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 481.0 | 0.0007 |
| pearl-research/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 883.0 | 0.0003 |
| reka | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 369.0 | 0.0011 |
| river | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1012.0 | 0.0006 |
| sail-research/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 5841.0 | 0.0008 |
| sail-research/us | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 5771.0 | 0.0009 |
| siliconflow/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1742.0 | 0.0005 |
| streamlake/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1455.0 | 0.0004 |
| wafer/us | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 529.0 | 0.0003 |
| cohere/nvfp4 | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 378.0 | 0.0004 |
| crusoe/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 788.0 | 0.0006 |
| doubleword/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 737.0 | 0.0005 |
| inference-net/us | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 510.0 | 0.0006 |
| kt/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 847.0 | 0.0004 |
| pareto-inference/nvfp4 | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 898.0 | 0.0003 |
| wafer/nvfp4 | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 589.0 | 0.0004 |
| z-ai/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1303.0 | 0.0007 |
| digitalocean | unknown | no | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 405.0 | 0.0005 |
| mistral/contributor | fp8 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: fireworks/spot/flex, wafer/us, pareto-inference/nvfp4, wafer/nvfp4, pearl-research/fp4, cohere/nvfp4, fireworks/spot, fireworks/flex, kt/fp8, near-ai/fp8, streamlake/fp8, digitalocean, doubleword/fp4, siliconflow/fp8, dekallm, particle-ai/nvfp4/us, fireworks/us/spot, coreweave/nvfp4, mistral/contributor, hyperbolic/zdr/bf16, river, crusoe/fp4, inworld/us, inference-net/us, inference-net/fp4, makora/fp4, modelrun/fp4, baidu/fp8, mistral/fp8, nebius/fp4, modal/fp4, fireworks, friendli, parasail/fp8, deepinfra/fp4, z-ai/fp8, inceptron/fp8, sail-research/us, sail-research/fp4, parasail/fast, baseten/fp8, fireworks/us, reka, particle-ai/nvfp4/fast. Prompts with no plurality (excluded from exact match): 0.

## gemma-4-31b-it (`google/gemma-4-31b-it`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| crusoe | unknown | yes | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 656.0 | 0.0007 |
| open-inference/bf16 | bf16 | yes | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 433.0 | 0.0005 |
| amazon-bedrock/us-east-2 | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 363.0 | 0.0007 |
| deepinfra/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1060.0 | 0.0008 |
| deepinfra/fp8/flex | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1271.0 | 0.0007 |
| deepinfra/fp8/priority | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 649.0 | 0.0013 |
| parasail/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 577.0 | 0.0007 |
| primeintellect/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 511.0 | 0.0008 |
| sambanova | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1388.0 | 0.0018 |
| siliconflow/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 812.0 | 0.0029 |
| chutes/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1375.0 | 0.0006 |
| deepinfra/turbo | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 306.0 | 0.0007 |
| featherless/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2977.0 | 0.0005 |
| friendli | unknown | yes | 86.7 | 15 | 2.50 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 260.0 | 0.0006 |
| coreweave/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 441.0 | 0.0005 |
| inworld/us | unknown | no | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 729.0 | 0.0005 |
| modal | unknown | no | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 443.0 | 0.0011 |
| modelrun/fp4 | fp4 | no | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 509.0 | 0.0006 |
| nextbit/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 399.0 | 0.0006 |
| akashml/fp4 | fp4 | yes | 73.3 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 534.0 | 0.0008 |
| inferact-vllm/openrouter | nvfp4 | yes | 73.3 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 387.0 | 0.0009 |
| kt/nvfp4 | nvfp4 | no | 73.3 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 461.0 | 0.0005 |
| inference-net/fp8/us | fp8 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: inference-net/fp8/us, open-inference/bf16, kt/nvfp4, coreweave/fp4, featherless/fp8, inworld/us, chutes/fp4, nextbit/fp4, modelrun/fp4, deepinfra/turbo, amazon-bedrock/us-east-2, crusoe, friendli, parasail/fp8, deepinfra/fp8/flex, primeintellect/fp8, akashml/fp4, deepinfra/fp8, inferact-vllm/openrouter, deepinfra/fp8/priority, modal, sambanova, siliconflow/fp8. Prompts with no plurality (excluded from exact match): 0.

## mimo-v2.6-pro (`xiaomi/mimo-v2.6-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 582.0 | 0.0017 |
| inworld | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 753.0 | 0.0016 |
| primalabs/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 865.0 | 0.0035 |
| xiaomi/fp8 | fp8 | no | 93.3 | 15 | 8 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1327.0 | 0.0019 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: inworld, deepinfra/fp8, xiaomi/fp8, primalabs/fp8. Prompts with no plurality (excluded from exact match): 0.

## Footer

- Rows: 2340; errors 57; misrouted 0; truncated (finish_reason length) 7; skipped by runtime budget stop 0.
- Prompts kept 15 of 15; dropped for budget: 0 ().
- Estimate before sending: $0.4398; billed: $0.1831; cap $2.0; runtime budget stop: False.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
