# Bitdepth scorecard 2026-12-25

Run `2026-12-25-live`, source `live`, started 2026-12-25T14:50:47Z, finished 2026-12-25T15:07:19Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseten/fp4/us | fp4 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 311.0 | 0.0008 |
| cerebras/fp16 | fp16 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 232.0 | 0.0026 |
| coreweave/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 882.0 | 0.0004 |
| amazon-bedrock | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 678.0 | 0.0018 |
| baseten/fp4 | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 317.0 | 0.0008 |
| crusoe/bf16 | bf16 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 368.0 | 0.0005 |
| deepinfra/bf16 | bf16 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3162.0 | 0.0004 |
| groq | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 270.0 | 0.0022 |
| parasail/fast | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 484.0 | 0.0016 |
| sambanova | unknown | no | 92.9 | 14 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 6.70 | 0 | 1 | 108290.5 | 0.0019 |
| amazon-bedrock/eu-west-1 | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 732.0 | 0.0018 |
| digitalocean | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1614.0 | 0.0008 |
| near-ai/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1274.0 | 0.0003 |
| parasail/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 603.0 | 0.0014 |
| primeintellect/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 419.0 | 0.0008 |
| google-vertex/global | unknown | yes | 80.0 | 15 | 0 | 1.00 | 66.7 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 445.0 | 0.0009 |
| siliconflow/fp8 | fp8 | no | 40.0 | 15 | 0 | 1.00 | 0.00 | 0.00 | 66.7 | 100.0 | 66.7 | 0.00 | 0 | 0 | 1739.0 | 0.0017 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 0.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| alibaba/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1888.0 | 0.0064 |
| deepinfra/fp8/priority | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 721.0 | 0.0060 |
| deepinfra/fp8/flex | fp8 | yes | 85.7 | 14 | 4.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1707.0 | 0.0037 |
| deepinfra/fp8 | fp8 | yes | 78.6 | 14 | 8 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1438.0 | 0.0051 |
| relace/fp4 | fp4 | no | 78.6 | 14 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 693.0 | 0.0038 |
| azure/us | unknown | no | 71.4 | 14 | 0.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1057.0 | 0.0086 |
| alibaba/us-east-1 | unknown | yes | 50.0 | 14 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1423.0 | 0.0068 |
| siliconflow/fp8 | fp8 | no | 50.0 | 14 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1525.0 | 0.0039 |
| baidu/fp8 | fp8 | no | 40.0 | 10 | 0.00 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 33.3 | 0 | 0 | 1539.0 | 0.0049 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/us-east-1, baidu/fp8, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 1.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fireworks/ultrafast | unknown | no | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 324.0 | 0.0054 |
| wafer/mxfp4 | mxfp4 | yes | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 287.0 | 0.0004 |
| ambient/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 561.0 | 0.0003 |
| baseten/fast | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 227.0 | 0.0024 |
| cloudflare | unknown | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1005.0 | 0.0002 |
| cohere/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 429.0 | 0.0001 |
| crusoe/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 449.0 | 0.0010 |
| crusoe/fp8/fast | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 389.0 | 0.0015 |
| doubleword/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 345.0 | 0.0005 |
| fireworks/flex | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 436.0 | 0.0002 |
| fireworks/spot | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 457.0 | 0.0003 |
| fireworks/spot/flex | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 444.0 | 0.0003 |
| inference-net/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 277.0 | 0.0003 |
| inference-net/us | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 292.0 | 0.0004 |
| inworld/us | unknown | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 343.0 | 0.0008 |
| makora/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 305.0 | 0.0007 |
| modal | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 368.0 | 0.0022 |
| modal/fast | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 344.0 | 0.0013 |
| primeintellect | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 296.0 | 0.0007 |
| alibaba | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 731.0 | 0.0004 |
| anyscale | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 427.0 | 0.0007 |
| baidu/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1081.0 | 0.0005 |
| coreweave/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 380.0 | 0.0008 |
| deepinfra/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 469.0 | 0.0004 |
| deepinfra/fp8/flex | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 632.0 | 0.0003 |
| digitalocean | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 412.0 | 0.0010 |
| inceptron/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 374.0 | 0.0011 |
| mistral/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 481.0 | 0.0014 |
| parasail/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 318.0 | 0.0014 |
| particle-ai/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 351.0 | 0.0009 |
| particle-ai/fp8/fast | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 275.0 | 0.0024 |
| reka | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 356.0 | 0.0005 |
| relace/prime | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 604.0 | 0.0003 |
| river | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 607.0 | 0.0006 |
| tenstorrent/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 784.0 | 0.0002 |
| venice/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 574.0 | 0.0007 |
| baseten | unknown | no | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 364.0 | 0.0016 |
| baseten/us | unknown | no | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 322.0 | 0.0018 |
| fireworks | unknown | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 492.0 | 0.0005 |
| fireworks/us | unknown | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 343.0 | 0.0007 |
| fireworks/us/spot | unknown | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 411.0 | 0.0011 |
| google-vertex/global | unknown | yes | 80.0 | 15 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 453.0 | 0.0016 |
| modelrun/fp4 | fp4 | no | 80.0 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 627.0 | 0.0002 |
| near-ai | unknown | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1444.0 | 0.0015 |
| pearl-research/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 760.0 | 0.0003 |
| relace | unknown | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 577.0 | 0.0004 |
| stepfun/fp8 | fp8 | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 640.0 | 0.0003 |
| streamlake/fp8 | fp8 | no | 80.0 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2775.0 | 0.0005 |
| wafer/us | mxfp4 | yes | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 403.0 | 0.0003 |
| hyperbolic/fp8 | fp8 | no | 73.3 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 769.0 | 0.0003 |
| primalabs | unknown | yes | 73.3 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 331.0 | 0.0004 |
| sail-research/fp4 | fp4 | yes | 73.3 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 699.0 | 0.0004 |
| sail-research/fp4/us | fp4 | yes | 73.3 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 726.0 | 0.0004 |
| siliconflow/fp8 | fp8 | no | 73.3 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1510.0 | 0.0007 |
| mistral/contributor | fp8 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/prime, wafer/us, ambient/fp4, cohere/fp8, pearl-research/fp4, particle-ai/fp8, tenstorrent/fp8, modelrun/fp4, wafer/mxfp4, hyperbolic/fp8, inference-net/us, inference-net/fp8, fireworks/spot/flex, stepfun/fp8, cloudflare, deepinfra/fp8/flex, sail-research/fp4/us, sail-research/fp4, streamlake/fp8, alibaba, baidu/fp8, deepinfra/fp8, relace, reka, primalabs, doubleword/fp8, river, venice/fp8, primeintellect, anyscale, fireworks/flex, fireworks/spot, makora/fp8, siliconflow/fp8, inworld/us, digitalocean, crusoe/fp8, fireworks/us/spot, mistral/contributor, modal, inceptron/fp4, coreweave/fp8, google-vertex/global, near-ai, mistral/fp8, fireworks, parasail/fp8, baseten/us, baseten, fireworks/us, modal/fast, crusoe/fp8/fast, particle-ai/fp8/fast, baseten/fast, fireworks/ultrafast. Prompts with no plurality (excluded from exact match): 0.

## mistral-large-4-0 (`mistralai/mistral-large-4-0`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mistral/zdr | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 66.7 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 2690.0 | 0.0095 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: mistral/zdr. Prompts with no plurality (excluded from exact match): 0.

## glm-5.3-flash (`z-ai/glm-5.3-flash`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baidu/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2525.0 | 0.0007 |
| baseten/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 390.0 | 0.0006 |
| cohere/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 438.0 | 0.0004 |
| coreweave/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 484.0 | 0.0006 |
| deepinfra/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 576.0 | 0.0008 |
| dekallm | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 746.0 | 0.0006 |
| digitalocean | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 508.0 | 0.0005 |
| doubleword/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 414.0 | 0.0005 |
| fireworks | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 848.0 | 0.0002 |
| fireworks/flex | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 867.0 | 0.0002 |
| fireworks/spot | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 912.0 | 0.0003 |
| fireworks/spot/flex | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 965.0 | 0.0002 |
| fireworks/us | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 466.0 | 0.0004 |
| fireworks/us/spot | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 461.0 | 0.0006 |
| hyperbolic/zdr/bf16 | bf16 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 861.0 | 0.0006 |
| inceptron/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 444.0 | 0.0008 |
| inworld/us | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 383.0 | 0.0006 |
| kt/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 690.0 | 0.0004 |
| makora/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 4016.0 | 0.0010 |
| mistral/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 607.0 | 0.0008 |
| parasail/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 514.0 | 0.0007 |
| pareto-inference/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 913.0 | 0.0003 |
| particle-ai/nvfp4/fast | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 258.0 | 0.0020 |
| particle-ai/nvfp4/us | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 435.0 | 0.0007 |
| pearl-research/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 560.0 | 0.0003 |
| river | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1302.0 | 0.0006 |
| sail-research/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3016.0 | 0.0009 |
| sail-research/us | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3016.0 | 0.0009 |
| siliconflow/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1603.0 | 0.0005 |
| wafer/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 474.0 | 0.0004 |
| wafer/us | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 495.0 | 0.0003 |
| z-ai/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1250.0 | 0.0007 |
| friendli | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 302.0 | 0.0007 |
| inference-net/us | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 547.0 | 0.0006 |
| modelrun/fp4 | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 508.0 | 0.0008 |
| near-ai/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1966.0 | 0.0005 |
| parasail/fast | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 451.0 | 0.0009 |
| reka | unknown | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 300.0 | 0.0011 |
| streamlake/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1412.0 | 0.0007 |
| crusoe/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 728.0 | 0.0006 |
| inference-net/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 534.0 | 0.0004 |
| modal/fp4 | fp4 | no | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 383.0 | 0.0008 |
| mistral/contributor | fp8 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: fireworks/spot/flex, wafer/us, pareto-inference/nvfp4, wafer/nvfp4, pearl-research/fp4, cohere/nvfp4, fireworks/spot, fireworks/flex, kt/fp8, near-ai/fp8, digitalocean, doubleword/fp4, siliconflow/fp8, dekallm, particle-ai/nvfp4/us, fireworks/us/spot, baseten/fp8, coreweave/nvfp4, mistral/contributor, hyperbolic/zdr/bf16, river, crusoe/fp4, inworld/us, streamlake/fp8, inference-net/us, inference-net/fp4, makora/fp4, modelrun/fp4, baidu/fp8, mistral/fp8, modal/fp4, fireworks, friendli, parasail/fp8, deepinfra/fp4, z-ai/fp8, inceptron/fp8, sail-research/us, sail-research/fp4, parasail/fast, fireworks/us, reka, particle-ai/nvfp4/fast. Prompts with no plurality (excluded from exact match): 0.

## gemma-4-31b-it (`google/gemma-4-31b-it`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| chutes/fp4 | fp4 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1350.0 | 0.0006 |
| crusoe | unknown | yes | 100.0 | 4 | n/a | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | n/a | 73.3 | 0 | 0 | 538.5 | 0.0002 |
| open-inference/bf16 | bf16 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 525.0 | 0.0005 |
| primeintellect/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 481.0 | 0.0003 |
| siliconflow/fp8 | fp8 | no | 100.0 | 14 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 908.0 | 0.0030 |
| amazon-bedrock/us-east-2 | unknown | no | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 399.0 | 0.0007 |
| coreweave/fp4 | fp4 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 348.0 | 0.0005 |
| deepinfra/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 687.0 | 0.0010 |
| deepinfra/fp8/flex | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1097.0 | 0.0007 |
| deepinfra/fp8/priority | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 465.0 | 0.0013 |
| deepinfra/turbo | fp4 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 699.0 | 0.0007 |
| featherless/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1303.0 | 0.0005 |
| inworld/us | unknown | no | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 392.0 | 0.0005 |
| parasail/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 682.0 | 0.0007 |
| sambanova | unknown | no | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2307.0 | 0.0018 |
| modal | unknown | no | 85.7 | 14 | 2.50 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 295.0 | 0.0012 |
| modelrun/fp4 | fp4 | no | 85.7 | 14 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 449.0 | 0.0006 |
| friendli | unknown | yes | 78.6 | 14 | 5 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 316.0 | 0.0006 |
| kt/nvfp4 | nvfp4 | yes | 78.6 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 524.0 | 0.0005 |
| nextbit/fp4 | fp4 | yes | 78.6 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 400.0 | 0.0006 |
| akashml/fp4 | fp4 | yes | 71.4 | 14 | 2.50 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 559.0 | 0.0008 |
| inferact-vllm/openrouter | nvfp4 | yes | 64.3 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 373.0 | 0.0009 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: primeintellect/fp8, open-inference/bf16, kt/nvfp4, coreweave/fp4, featherless/fp8, inworld/us, chutes/fp4, nextbit/fp4, modelrun/fp4, deepinfra/turbo, amazon-bedrock/us-east-2, crusoe, friendli, parasail/fp8, deepinfra/fp8/flex, akashml/fp4, deepinfra/fp8, inferact-vllm/openrouter, deepinfra/fp8/priority, modal, sambanova, siliconflow/fp8. Prompts with no plurality (excluded from exact match): 1.

## mimo-v2.6-pro (`xiaomi/mimo-v2.6-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 335.0 | 0.0017 |
| inworld/us | unknown | no | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 937.0 | 0.0016 |
| primalabs/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 448.0 | 0.0117 |
| xiaomi/fp8 | fp8 | no | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1623.0 | 0.0020 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: inworld/us, deepinfra/fp8, xiaomi/fp8, primalabs/fp8. Prompts with no plurality (excluded from exact match): 1.

## Footer

- Rows: 2265; errors 47; misrouted 0; truncated (finish_reason length) 11; skipped by runtime budget stop 0.
- Prompts kept 15 of 15; dropped for budget: 0 ().
- Estimate before sending: $0.4404; billed: $0.1862; cap $2.0; runtime budget stop: False.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
