# Bitdepth scorecard 2026-12-17

Run `2026-12-17-live`, source `live`, started 2026-12-17T14:26:15Z, finished 2026-12-17T14:44:08Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseten/fp4 | fp4 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 436.0 | 0.0008 |
| cerebras/fp16 | fp16 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 222.0 | 0.0025 |
| baseten/fp4/us | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 462.0 | 0.0008 |
| coreweave/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1300.0 | 0.0004 |
| deepinfra/bf16 | bf16 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1831.0 | 0.0004 |
| digitalocean | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2105.0 | 0.0006 |
| groq | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 359.0 | 0.0022 |
| primeintellect/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 500.0 | 0.0008 |
| amazon-bedrock | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 362.0 | 0.0015 |
| amazon-bedrock/eu-west-1 | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 902.0 | 0.0018 |
| crusoe/bf16 | bf16 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 403.0 | 0.0004 |
| google-vertex/global | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 473.0 | 0.0009 |
| near-ai/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 955.0 | 0.0003 |
| parasail/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 607.0 | 0.0015 |
| sambanova | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 10439.0 | 0.0020 |
| nebius/fp4 | fp4 | yes | 73.3 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 450.0 | 0.0012 |
| parasail/fast | fp4 | yes | 73.3 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 618.0 | 0.0017 |
| siliconflow/fp8 | fp8 | no | 53.3 | 15 | 0 | 1.00 | 33.3 | 0.00 | 66.7 | 100.0 | 66.7 | 0.00 | 0 | 0 | 1544.0 | 0.0017 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 0.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8 | fp8 | yes | 100.0 | 12 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 866.0 | 0.0053 |
| deepinfra/fp8/flex | fp8 | yes | 100.0 | 12 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1807.0 | 0.0036 |
| alibaba/fp8 | fp8 | yes | 91.7 | 12 | 8 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2022.0 | 0.0062 |
| deepinfra/fp8/priority | fp8 | yes | 91.7 | 12 | 8 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1069.0 | 0.0068 |
| streamlake/fp8 | fp8 | no | 83.3 | 12 | 4.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2702.0 | 0.0021 |
| azure/us | unknown | no | 75.0 | 12 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 984.0 | 0.0084 |
| relace/fp4 | fp4 | no | 75.0 | 12 | 8 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 620.0 | 0.0038 |
| alibaba/fp8/us-east-1 | fp8 | yes | 50.0 | 12 | 0.00 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1511.0 | 0.0068 |
| baidu/fp8 | fp8 | no | 50.0 | 12 | 0.00 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1833.0 | 0.0074 |
| siliconflow/fp8 | fp8 | no | 50.0 | 12 | 0.00 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1558.0 | 0.0038 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, streamlake/fp8, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/fp8/us-east-1, baidu/fp8, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 3.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| alibaba | unknown | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 683.0 | 0.0004 |
| ambient/fp4 | fp4 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1270.0 | 0.0002 |
| baseten/fast | unknown | no | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 238.0 | 0.0035 |
| baseten/us | unknown | no | 100.0 | 7 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 46.7 | 0 | 0 | 633.0 | 0.0007 |
| cloudflare | unknown | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 715.0 | 0.0003 |
| coreweave/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 379.0 | 0.0014 |
| crusoe/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 426.0 | 0.0010 |
| crusoe/fp8/fast | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 437.0 | 0.0014 |
| deepinfra/fp8/flex | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 751.0 | 0.0003 |
| digitalocean | unknown | no | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 458.0 | 0.0009 |
| doubleword/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 618.0 | 0.0005 |
| fireworks/flex | unknown | no | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 455.0 | 0.0003 |
| fireworks/spot/flex | unknown | no | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 524.0 | 0.0003 |
| hyperbolic/fp8 | fp8 | no | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 601.0 | 0.0004 |
| inference-net/us | fp8 | yes | 100.0 | 13 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 6.70 | 0 | 0 | 591.0 | 0.0003 |
| mistral/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 782.0 | 0.0014 |
| modal | unknown | no | 100.0 | 9 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 33.3 | 0 | 0 | 762.0 | 0.0007 |
| modal/fast | unknown | no | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 427.0 | 0.0023 |
| morph/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2093.0 | 0.0004 |
| parasail/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 355.0 | 0.0014 |
| primeintellect | unknown | no | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 289.0 | 0.0009 |
| reka | unknown | no | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 657.0 | 0.0005 |
| sail-research/fp4 | fp4 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 640.0 | 0.0002 |
| sail-research/fp4/us | fp4 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 644.0 | 0.0004 |
| venice/fp8 | fp8 | no | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 716.0 | 0.0005 |
| wafer/mxfp4 | mxfp4 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 292.0 | 0.0003 |
| wafer/us | mxfp4 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 242.0 | 0.0003 |
| anyscale | unknown | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 561.0 | 0.0007 |
| baidu/fp8 | fp8 | no | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1075.0 | 0.0014 |
| cohere/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 630.0 | 0.0003 |
| deepinfra/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 701.0 | 0.0004 |
| fireworks/spot | unknown | no | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1318.0 | 0.0007 |
| fireworks/us | unknown | no | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 427.0 | 0.0006 |
| fireworks/us/spot | unknown | no | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 417.0 | 0.0010 |
| google-vertex/global | unknown | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 427.0 | 0.0014 |
| inceptron/fp4 | fp4 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 922.0 | 0.0008 |
| makora/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 263.0 | 0.0008 |
| particle-ai/us | unknown | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 453.0 | 0.0005 |
| particle-ai/us/fast | unknown | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 305.0 | 0.0027 |
| river | unknown | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 671.0 | 0.0005 |
| tenstorrent/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 893.0 | 0.0003 |
| inference-net/fp8 | fp8 | yes | 91.7 | 12 | 0 | 1.00 | 0.00 | 100.0 | 50.0 | 100.0 | 100.0 | 13.3 | 0 | 0 | 479.0 | 0.0003 |
| baseten | unknown | no | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 439.0 | 0.0019 |
| confidential-ai/fp8 | fp8 | yes | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1100.0 | 0.0015 |
| fireworks | unknown | no | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1428.0 | 0.0005 |
| modelrun/fp4 | fp4 | no | 85.7 | 14 | 0.00 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 680.0 | 0.0003 |
| near-ai | unknown | no | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2249.0 | 0.0015 |
| relace/prime | fp4 | no | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 543.0 | 0.0003 |
| siliconflow/fp8 | fp8 | no | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3032.0 | 0.0007 |
| inworld | unknown | yes | 78.6 | 14 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 418.0 | 0.0015 |
| morph/fast | fp8 | yes | 78.6 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 393.0 | 0.0028 |
| nebius/fp4 | fp4 | yes | 78.6 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 574.0 | 0.0014 |
| pearl-research/fp4 | fp4 | yes | 78.6 | 14 | 0 | 1.00 | 66.7 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 772.0 | 0.0003 |
| relace/fp4 | fp4 | no | 78.6 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 502.0 | 0.0005 |
| stepfun/fp8 | fp8 | no | 78.6 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 548.0 | 0.0003 |
| streamlake/fp8 | fp8 | no | 78.6 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1648.0 | 0.0004 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/prime, wafer/us, ambient/fp4, cohere/fp8, pearl-research/fp4, particle-ai/us, tenstorrent/fp8, morph/fp8, modelrun/fp4, wafer/mxfp4, inference-net/us, inference-net/fp8, fireworks/spot/flex, stepfun/fp8, cloudflare, deepinfra/fp8/flex, sail-research/fp4/us, sail-research/fp4, streamlake/fp8, alibaba, deepinfra/fp8, hyperbolic/fp8, relace/fp4, reka, doubleword/fp8, venice/fp8, river, anyscale, fireworks/flex, fireworks/spot, siliconflow/fp8, inceptron/fp4, makora/fp8, primeintellect, digitalocean, crusoe/fp8, fireworks/us/spot, modal, baidu/fp8, inworld, confidential-ai/fp8, google-vertex/global, nebius/fp4, coreweave/fp8, near-ai, mistral/fp8, fireworks, parasail/fp8, baseten/us, baseten, fireworks/us, modal/fast, crusoe/fp8/fast, particle-ai/us/fast, morph/fast, baseten/fast. Prompts with no plurality (excluded from exact match): 1.

## mistral-large-4-0 (`mistralai/mistral-large-4-0`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mistral/zdr | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2752.0 | 0.0096 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: mistral/zdr. Prompts with no plurality (excluded from exact match): 0.

## glm-5.3-flash (`z-ai/glm-5.3-flash`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cohere/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 507.0 | 0.0004 |
| inceptron/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 794.0 | 0.0007 |
| ionstream/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2177.0 | 0.0005 |
| nebius/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 729.0 | 0.0008 |
| parasail/fast | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 402.0 | 0.0009 |
| parasail/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 682.0 | 0.0007 |
| pareto-inference/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2314.0 | 0.0003 |
| particle-ai/nvfp4/fast | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 323.0 | 0.0020 |
| particle-ai/nvfp4/us | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 376.0 | 0.0007 |
| pearl-research/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 802.0 | 0.0004 |
| reka | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 418.0 | 0.0011 |
| sail-research/us | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2581.0 | 0.0009 |
| siliconflow/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1620.0 | 0.0005 |
| wafer/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1395.0 | 0.0004 |
| wafer/us | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2169.0 | 0.0003 |
| z-ai/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1317.0 | 0.0008 |
| baidu/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2916.0 | 0.0007 |
| baseten/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 568.0 | 0.0010 |
| coreweave/nvfp4 | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 510.0 | 0.0006 |
| crusoe/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 802.0 | 0.0006 |
| deepinfra/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 568.0 | 0.0007 |
| doubleword/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 642.0 | 0.0005 |
| fireworks | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1202.0 | 0.0002 |
| fireworks/flex | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 567.0 | 0.0002 |
| fireworks/spot | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1238.0 | 0.0004 |
| fireworks/us | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 529.0 | 0.0005 |
| fireworks/us/spot | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 612.0 | 0.0006 |
| hyperbolic/bf16 | bf16 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 769.0 | 0.0004 |
| inference-net/us | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 576.0 | 0.0007 |
| inworld | unknown | no | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 288.0 | 0.0007 |
| mistral/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 550.0 | 0.0008 |
| modal/fp4 | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 422.0 | 0.0007 |
| modelrun/fp4 | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 424.0 | 0.0007 |
| near-ai/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1544.0 | 0.0005 |
| relace/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1185.0 | 0.0004 |
| river | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 863.0 | 0.0006 |
| sail-research/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2480.0 | 0.0009 |
| fireworks/spot/flex | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 624.0 | 0.0002 |
| friendli | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 309.0 | 0.0008 |
| inference-net/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 520.0 | 0.0006 |
| kt | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1409.0 | 0.0004 |
| makora/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 395.0 | 0.0006 |
| digitalocean | unknown | no | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 640.0 | 0.0005 |
| morph/turbo | nvfp4 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: fireworks/spot/flex, wafer/us, pareto-inference/nvfp4, wafer/nvfp4, pearl-research/fp4, relace/fp4, cohere/nvfp4, fireworks/spot, fireworks/flex, kt, near-ai/fp8, hyperbolic/bf16, digitalocean, doubleword/fp4, ionstream/nvfp4, siliconflow/fp8, particle-ai/nvfp4/us, fireworks/us/spot, coreweave/nvfp4, river, crusoe/fp4, inference-net/us, inference-net/fp4, makora/fp4, inworld, modelrun/fp4, baidu/fp8, mistral/fp8, nebius/fp4, modal/fp4, inceptron/fp8, fireworks, friendli, parasail/fp8, deepinfra/fp4, z-ai/fp8, sail-research/us, sail-research/fp4, parasail/fast, baseten/fp8, fireworks/us, reka, morph/turbo, particle-ai/nvfp4/fast. Prompts with no plurality (excluded from exact match): 0.

## gemma-4-31b-it (`google/gemma-4-31b-it`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| crusoe | unknown | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 367.0 | 0.0007 |
| deepinfra/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 688.0 | 0.0009 |
| featherless/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2154.0 | 0.0006 |
| primeintellect/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 476.0 | 0.0008 |
| amazon-bedrock/us-east-2 | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 408.0 | 0.0007 |
| chutes/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1467.0 | 0.0005 |
| coreweave/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 419.0 | 0.0005 |
| deepinfra/fp8/flex | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1245.0 | 0.0007 |
| deepinfra/fp8/priority | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 710.0 | 0.0013 |
| friendli | unknown | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 367.0 | 0.0007 |
| makora/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 434.0 | 0.0006 |
| sambanova | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1597.0 | 0.0018 |
| siliconflow/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 763.0 | 0.0030 |
| modal | unknown | no | 86.7 | 15 | 2.50 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 315.0 | 0.0012 |
| modelrun/fp4 | fp4 | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 455.0 | 0.0006 |
| nextbit/fp4 | fp4 | yes | 86.7 | 15 | 2.50 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 367.0 | 0.0006 |
| parasail/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 592.0 | 0.0007 |
| akashml/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 474.0 | 0.0008 |
| deepinfra/turbo | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 308.0 | 0.0007 |
| inferact-vllm/openrouter | nvfp4 | yes | 73.3 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 452.0 | 0.0009 |
| kt | unknown | no | 73.3 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 607.0 | 0.0005 |
| inferact-vllm/nvfp4 | nvfp4 | yes | 66.7 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 413.0 | 0.0008 |
| open-inference/bf16 | bf16 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: chutes/fp4, open-inference/bf16, kt, coreweave/fp4, makora/fp8, featherless/fp8, nextbit/fp4, modelrun/fp4, deepinfra/turbo, amazon-bedrock/us-east-2, crusoe, friendli, parasail/fp8, deepinfra/fp8/flex, akashml/fp4, primeintellect/fp8, deepinfra/fp8, inferact-vllm/openrouter, inferact-vllm/nvfp4, deepinfra/fp8/priority, modal, sambanova, siliconflow/fp8. Prompts with no plurality (excluded from exact match): 0.

## mimo-v2.6-pro (`xiaomi/mimo-v2.6-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| primalabs/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 848.0 | 0.0086 |
| xiaomi/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1746.0 | 0.0019 |
| deepinfra/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 554.0 | 0.0017 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: deepinfra/fp8, xiaomi/fp8, primalabs/fp8. Prompts with no plurality (excluded from exact match): 0.

## Footer

- Rows: 2325; errors 45; misrouted 0; truncated (finish_reason length) 9; skipped by runtime budget stop 0.
- Prompts kept 15 of 15; dropped for budget: 0 ().
- Estimate before sending: $0.4554; billed: $0.191; cap $2.0; runtime budget stop: False.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
