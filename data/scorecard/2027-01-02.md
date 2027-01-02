# Bitdepth scorecard 2027-01-02

Run `2027-01-02-live`, source `live`, started 2027-01-02T14:36:40Z, finished 2027-01-02T14:52:40Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseten/fp4/us | fp4 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 452.0 | 0.0011 |
| coreweave/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 860.0 | 0.0004 |
| deepinfra/bf16 | bf16 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2679.0 | 0.0004 |
| amazon-bedrock/eu-west-1 | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 833.0 | 0.0017 |
| baseten/fp4 | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 406.0 | 0.0011 |
| cerebras/fp16 | fp16 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 176.0 | 0.0025 |
| crusoe/bf16 | bf16 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 334.0 | 0.0005 |
| google-vertex/global | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 401.0 | 0.0008 |
| groq | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 255.0 | 0.0023 |
| near-ai/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 741.0 | 0.0003 |
| parasail/fast | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 465.0 | 0.0015 |
| sambanova | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 603.0 | 0.0018 |
| chutes/mxfp4 | mxfp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1881.0 | 0.0022 |
| digitalocean | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1021.0 | 0.0006 |
| parasail/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 534.0 | 0.0010 |
| amazon-bedrock | unknown | no | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 777.0 | 0.0018 |
| primeintellect/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 546.0 | 0.0005 |
| siliconflow/fp8 | fp8 | no | 53.3 | 15 | 0 | 1.00 | 66.7 | 0.00 | 0.00 | 100.0 | 66.7 | 0.00 | 0 | 0 | 1718.0 | 0.0017 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 0.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8/priority | fp8 | yes | 92.9 | 14 | 49 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 814.0 | 0.0059 |
| baidu/fp8 | fp8 | no | 85.7 | 14 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1663.0 | 0.0019 |
| deepinfra/fp8 | fp8 | yes | 78.6 | 14 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1404.0 | 0.0051 |
| deepinfra/fp8/flex | fp8 | yes | 78.6 | 14 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1608.0 | 0.0036 |
| inworld/fp8 | fp8 | no | 78.6 | 14 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 473.0 | 0.0057 |
| alibaba/fp8 | fp8 | yes | 71.4 | 14 | 28.0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1648.0 | 0.0062 |
| azure/us | unknown | no | 71.4 | 14 | 1.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1205.0 | 0.0083 |
| streamlake/fp8 | fp8 | no | 64.3 | 14 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2467.0 | 0.0010 |
| alibaba/us-east-1 | unknown | yes | 42.9 | 14 | 0.00 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1366.0 | 0.0069 |
| siliconflow/fp8 | fp8 | no | 42.9 | 14 | 0.00 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1902.0 | 0.0039 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: streamlake/fp8, baidu/fp8, siliconflow/fp8, deepinfra/fp8/flex, inworld/fp8, deepinfra/fp8, alibaba/fp8, alibaba/us-east-1, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 1.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| alibaba | unknown | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 554.0 | 0.0004 |
| inference-net/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 448.0 | 0.0003 |
| inference-net/us | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 466.0 | 0.0004 |
| makora/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 342.0 | 0.0007 |
| primalabs | unknown | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 392.0 | 0.0003 |
| ambient/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 398.0 | 0.0002 |
| anyscale/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 503.0 | 0.0007 |
| baseten | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 298.0 | 0.0009 |
| baseten/fast | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 286.0 | 0.0027 |
| baseten/us | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 289.0 | 0.0014 |
| coreweave/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 325.0 | 0.0008 |
| crusoe/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 534.0 | 0.0010 |
| crusoe/fp8/fast | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 551.0 | 0.0019 |
| deepinfra/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 322.0 | 0.0004 |
| doubleword/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 348.0 | 0.0006 |
| fireworks | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 343.0 | 0.0004 |
| fireworks/flex | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 402.0 | 0.0002 |
| fireworks/spot | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 418.0 | 0.0006 |
| fireworks/spot/flex | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 344.0 | 0.0003 |
| fireworks/ultrafast | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 362.0 | 0.0055 |
| fireworks/us | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 417.0 | 0.0006 |
| fireworks/us/spot | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 442.0 | 0.0008 |
| google-vertex/global | unknown | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 511.0 | 0.0014 |
| modal | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 304.0 | 0.0023 |
| modal/fast | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 339.0 | 0.0013 |
| morph/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 294.0 | 0.0008 |
| parasail/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 287.0 | 0.0014 |
| particle-ai/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 292.0 | 0.0005 |
| primeintellect | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 293.0 | 0.0007 |
| river | unknown | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 621.0 | 0.0005 |
| cohere/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1266.0 | 0.0002 |
| deepinfra/fp8/flex | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 979.0 | 0.0003 |
| digitalocean | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 593.0 | 0.0009 |
| hyperbolic/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 618.0 | 0.0004 |
| inceptron/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 935.0 | 0.0008 |
| mistral/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1120.0 | 0.0014 |
| near-ai | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1458.0 | 0.0014 |
| particle-ai/fp8/fast | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 279.0 | 0.0027 |
| reka | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 459.0 | 0.0005 |
| relace/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 853.0 | 0.0005 |
| wafer/mxfp4 | mxfp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 349.0 | 0.0004 |
| wafer/us | mxfp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 428.0 | 0.0002 |
| baidu/fp8 | fp8 | no | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 775.0 | 0.0003 |
| modelrun/fp4 | fp4 | no | 80.0 | 15 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 683.0 | 0.0003 |
| pearl-research/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 480.0 | 0.0003 |
| stepfun/fp8 | fp8 | no | 73.3 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 797.0 | 0.0003 |
| streamlake/fp8 | fp8 | no | 73.3 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1936.0 | 0.0004 |
| mistral/contributor | fp8 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |
| sail-research/fp4 | fp4 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |
| sail-research/fp4/us | fp4 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: wafer/us, ambient/fp4, cohere/fp8, primalabs, pearl-research/fp4, particle-ai/fp8, baidu/fp8, modelrun/fp4, wafer/mxfp4, hyperbolic/fp8, inference-net/us, inference-net/fp8, fireworks/spot/flex, stepfun/fp8, streamlake/fp8, deepinfra/fp8/flex, sail-research/fp4/us, sail-research/fp4, alibaba, deepinfra/fp8, reka, river, relace/fp8, primeintellect, doubleword/fp8, anyscale/fp8, fireworks/flex, fireworks/spot, makora/fp8, digitalocean, inceptron/fp4, crusoe/fp8, morph/fp8, fireworks/us/spot, mistral/contributor, modal, coreweave/fp8, baseten/us, google-vertex/global, near-ai, mistral/fp8, fireworks, baseten, parasail/fp8, fireworks/us, modal/fast, crusoe/fp8/fast, particle-ai/fp8/fast, baseten/fast, fireworks/ultrafast. Prompts with no plurality (excluded from exact match): 0.

## mistral-large-4-0 (`mistralai/mistral-large-4-0`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mistral/zdr | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 33.3 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 2 | 2872.0 | 0.0112 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: mistral/zdr. Prompts with no plurality (excluded from exact match): 0.

## glm-5.3-flash (`z-ai/glm-5.3-flash`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baidu/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2566.0 | 0.0007 |
| baseten/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 534.0 | 0.0008 |
| cohere/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 494.0 | 0.0004 |
| coreweave/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 527.0 | 0.0006 |
| crusoe/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 900.0 | 0.0006 |
| deepinfra/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 616.0 | 0.0007 |
| dekallm | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 833.0 | 0.0005 |
| digitalocean | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 681.0 | 0.0005 |
| doubleword/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 459.0 | 0.0005 |
| fireworks | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 617.0 | 0.0003 |
| fireworks/flex | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1353.0 | 0.0002 |
| fireworks/spot | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 725.0 | 0.0004 |
| fireworks/spot/flex | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1645.0 | 0.0002 |
| fireworks/us | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 546.0 | 0.0004 |
| fireworks/us/spot | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 468.0 | 0.0006 |
| friendli | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 436.0 | 0.0008 |
| hyperbolic/zdr/bf16 | bf16 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 982.0 | 0.0006 |
| inceptron/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 479.0 | 0.0008 |
| inference-net/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 503.0 | 0.0004 |
| inworld/nvfp4 | nvfp4 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 400.0 | 0.0007 |
| makora/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3005.0 | 0.0011 |
| mistral/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 700.0 | 0.0008 |
| modelrun/fp4 | fp4 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 545.0 | 0.0006 |
| near-ai/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1081.0 | 0.0005 |
| parasail/fast | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 439.0 | 0.0009 |
| parasail/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 458.0 | 0.0007 |
| particle-ai/nvfp4/fast | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 299.0 | 0.0020 |
| pearl-research/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 673.0 | 0.0004 |
| reka | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 364.0 | 0.0011 |
| river | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 794.0 | 0.0006 |
| sail-research/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3058.0 | 0.0009 |
| sail-research/us | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3070.0 | 0.0009 |
| siliconflow/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1518.0 | 0.0005 |
| streamlake/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1819.0 | 0.0006 |
| wafer/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 440.0 | 0.0008 |
| wafer/us | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 481.0 | 0.0003 |
| z-ai/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1475.0 | 0.0008 |
| kt/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 580.0 | 0.0004 |
| modal/fp4 | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 459.0 | 0.0007 |
| open-inference/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 416.0 | 0.0007 |
| inference-net/us | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 517.0 | 0.0006 |
| ionstream/nvfp4 | nvfp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 642.0 | 0.0002 |
| mistral/contributor | fp8 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |
| pareto-inference/nvfp4 | nvfp4 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: fireworks/spot/flex, wafer/us, ionstream/nvfp4, pareto-inference/nvfp4, pearl-research/fp4, cohere/nvfp4, fireworks/spot, fireworks/flex, kt/fp8, dekallm, near-ai/fp8, digitalocean, doubleword/fp4, siliconflow/fp8, fireworks/us/spot, streamlake/fp8, coreweave/nvfp4, mistral/contributor, hyperbolic/zdr/bf16, river, crusoe/fp4, open-inference/fp4, inworld/nvfp4, inference-net/us, inference-net/fp4, makora/fp4, modelrun/fp4, baidu/fp8, mistral/fp8, modal/fp4, fireworks, friendli, wafer/nvfp4, parasail/fp8, baseten/fp8, deepinfra/fp4, z-ai/fp8, inceptron/fp8, sail-research/us, sail-research/fp4, parasail/fast, fireworks/us, reka, particle-ai/nvfp4/fast. Prompts with no plurality (excluded from exact match): 0.

## gemma-4-31b-it (`google/gemma-4-31b-it`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 908.0 | 0.0010 |
| deepinfra/fp8/flex | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1166.0 | 0.0007 |
| deepinfra/fp8/priority | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 939.0 | 0.0013 |
| friendli | unknown | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 196.0 | 0.0007 |
| parasail/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 549.0 | 0.0007 |
| amazon-bedrock/us-east-2 | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 324.0 | 0.0007 |
| crusoe | unknown | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 583.0 | 0.0007 |
| deepinfra/turbo | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 402.0 | 0.0008 |
| featherless/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2191.0 | 0.0005 |
| primeintellect/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 473.0 | 0.0003 |
| chutes/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1359.0 | 0.0005 |
| modal | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 256.0 | 0.0011 |
| sambanova | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1265.0 | 0.0018 |
| siliconflow/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 800.0 | 0.0029 |
| coreweave/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 297.0 | 0.0005 |
| modelrun/fp4 | fp4 | no | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 425.0 | 0.0006 |
| akashml/fp4 | fp4 | yes | 73.3 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 540.0 | 0.0008 |
| inworld/nvfp4 | nvfp4 | no | 73.3 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 333.0 | 0.0005 |
| inferact-vllm/openrouter | nvfp4 | yes | 66.7 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 306.0 | 0.0009 |
| kt/nvfp4 | nvfp4 | yes | 66.7 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 679.0 | 0.0005 |
| nextbit/fp4 | fp4 | yes | 66.7 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 363.0 | 0.0006 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: primeintellect/fp8, chutes/fp4, kt/nvfp4, coreweave/fp4, featherless/fp8, inworld/nvfp4, nextbit/fp4, modelrun/fp4, deepinfra/turbo, amazon-bedrock/us-east-2, crusoe, friendli, parasail/fp8, deepinfra/fp8/flex, akashml/fp4, deepinfra/fp8, inferact-vllm/openrouter, deepinfra/fp8/priority, modal, sambanova, siliconflow/fp8. Prompts with no plurality (excluded from exact match): 0.

## mimo-v2.6-pro (`xiaomi/mimo-v2.6-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 504.0 | 0.0017 |
| inworld/fp8 | fp8 | no | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 515.0 | 0.0016 |
| xiaomi/fp8 | fp8 | no | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1350.0 | 0.0016 |
| primalabs/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1360.0 | 0.0034 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: inworld/fp8, deepinfra/fp8, xiaomi/fp8, primalabs/fp8. Prompts with no plurality (excluded from exact match): 1.

## Footer

- Rows: 2220; errors 75; misrouted 0; truncated (finish_reason length) 4; skipped by runtime budget stop 0.
- Prompts kept 15 of 15; dropped for budget: 0 ().
- Estimate before sending: $0.4114; billed: $0.1765; cap $2.0; runtime budget stop: False.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
