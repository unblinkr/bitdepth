# Bitdepth scorecard 2026-12-14

Run `2026-12-14-live`, source `live`, started 2026-12-14T02:31:32Z, finished 2026-12-14T02:44:44Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| amazon-bedrock/eu-west-1 | unknown | no | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 1 | 643.0 | 0.0020 |
| deepinfra/bf16 | bf16 | yes | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 2702.0 | 0.0004 |
| parasail/fast | fp4 | yes | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 1 | 487.0 | 0.0020 |
| sambanova | unknown | no | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 716.0 | 0.0020 |
| baseten/fp4/us | fp4 | no | 92.9 | 14 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 360.0 | 0.0011 |
| cerebras/fp16 | fp16 | yes | 92.9 | 14 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 236.0 | 0.0027 |
| google-vertex/global | unknown | yes | 92.9 | 14 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 439.0 | 0.0008 |
| primeintellect/fp4 | fp4 | yes | 92.9 | 14 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 539.0 | 0.0008 |
| amazon-bedrock | unknown | no | 85.7 | 14 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 262.0 | 0.0015 |
| baseten/fp4 | fp4 | no | 85.7 | 14 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 354.0 | 0.0010 |
| coreweave/fp4 | fp4 | yes | 85.7 | 14 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 611.0 | 0.0004 |
| crusoe/bf16 | bf16 | yes | 85.7 | 14 | 0.00 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 386.0 | 0.0006 |
| digitalocean | unknown | no | 85.7 | 14 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1296.0 | 0.0009 |
| groq | unknown | yes | 85.7 | 14 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 241.0 | 0.0022 |
| near-ai/fp4 | fp4 | yes | 85.7 | 14 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1027.0 | 0.0003 |
| nebius/fp4 | fp4 | yes | 85.7 | 14 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 401.0 | 0.0012 |
| parasail/fp4 | fp4 | yes | 85.7 | 14 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 553.0 | 0.0017 |
| siliconflow/fp8 | fp8 | no | 42.9 | 14 | 0.00 | 1.00 | 33.3 | 33.3 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1904.0 | 0.0017 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 1.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| streamlake/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2272.0 | 0.0005 |
| deepinfra/fp8 | fp8 | yes | 86.7 | 15 | 7.50 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 763.0 | 0.0058 |
| relace/fp4 | fp4 | no | 86.7 | 15 | 3.50 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 704.0 | 0.0037 |
| deepinfra/fp8/priority | fp8 | yes | 80.0 | 15 | 8 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 814.0 | 0.0058 |
| alibaba/fp8 | fp8 | yes | 73.3 | 15 | 4.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1590.0 | 0.0062 |
| baidu/fp8 | fp8 | no | 73.3 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1213.0 | 0.0009 |
| deepinfra/fp8/flex | fp8 | yes | 66.7 | 15 | 3 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1497.0 | 0.0032 |
| azure/us | unknown | no | 60.0 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 979.0 | 0.0085 |
| siliconflow/fp8 | fp8 | no | 46.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1412.0 | 0.0039 |
| alibaba/fp8/us-east-1 | fp8 | yes | 40.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1129.0 | 0.0067 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: baidu/fp8, streamlake/fp8, relace/fp4, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/fp8/us-east-1, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 0.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ambient/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 453.0 | 0.0002 |
| inceptron/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 525.0 | 0.0008 |
| primeintellect | unknown | no | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 330.0 | 0.0008 |
| siliconflow/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1077.0 | 0.0007 |
| stepfun/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 732.0 | 0.0003 |
| cohere/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 413.0 | 0.0002 |
| coreweave/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 357.0 | 0.0010 |
| crusoe/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 643.0 | 0.0010 |
| crusoe/fp8/fast | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 706.0 | 0.0008 |
| deepinfra/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 431.0 | 0.0004 |
| fireworks | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 628.0 | 0.0004 |
| fireworks/us | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 390.0 | 0.0006 |
| makora/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 332.0 | 0.0007 |
| mistral/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 484.0 | 0.0014 |
| modal | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 609.0 | 0.0011 |
| modal/fast | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 341.0 | 0.0022 |
| morph/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 479.0 | 0.0003 |
| pareto-inference/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1071.0 | 0.0007 |
| particle-ai/us/fast | unknown | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 418.0 | 0.0027 |
| reka | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 534.0 | 0.0005 |
| river | unknown | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 674.0 | 0.0005 |
| alibaba | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 893.0 | 0.0008 |
| baseten | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 357.0 | 0.0011 |
| baseten/fast | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 296.0 | 0.0029 |
| cloudflare | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 582.0 | 0.0003 |
| deepinfra/fp8/flex | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 524.0 | 0.0003 |
| digitalocean | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 530.0 | 0.0009 |
| doubleword/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 384.0 | 0.0009 |
| featherless/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 791.0 | 0.0010 |
| fireworks/flex | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 755.0 | 0.0002 |
| fireworks/spot | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 657.0 | 0.0007 |
| fireworks/spot/flex | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 827.0 | 0.0003 |
| fireworks/us/spot | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 396.0 | 0.0010 |
| google-vertex/global | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 484.0 | 0.0014 |
| inference-net/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 445.0 | 0.0004 |
| inference-net/us | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 392.0 | 0.0005 |
| parasail/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 375.0 | 0.0014 |
| particle-ai/global | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 678.0 | 0.0004 |
| particle-ai/us | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 310.0 | 0.0005 |
| particle-ai/us/flex | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 229.0 | 0.0004 |
| pearl-research/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 704.0 | 0.0003 |
| sail-research/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 817.0 | 0.0002 |
| sail-research/fp4/us | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 667.0 | 0.0002 |
| tenstorrent/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 777.0 | 0.0003 |
| venice/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1047.0 | 0.0008 |
| wafer/mxfp4 | mxfp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 347.0 | 0.0003 |
| wafer/us | mxfp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 333.0 | 0.0003 |
| baidu/fp8 | fp8 | no | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 868.0 | 0.0004 |
| ionstream | unknown | yes | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 370.0 | 0.0009 |
| morph/fast | fp8 | yes | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 420.0 | 0.0027 |
| near-ai | unknown | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2002.0 | 0.0015 |
| nebius/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 704.0 | 0.0014 |
| relace/fp4 | fp4 | no | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 482.0 | 0.0002 |
| relace/prime | fp4 | no | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 425.0 | 0.0002 |
| primalabs | unknown | yes | 78.6 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 6.70 | 0 | 0 | 502.5 | 0.0005 |
| streamlake/fp8 | fp8 | no | 73.3 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1762.0 | 0.0005 |
| deepseek | unknown | no | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/prime, sail-research/fp4/us, sail-research/fp4, wafer/us, particle-ai/us/flex, ambient/fp4, cohere/fp8, pearl-research/fp4, particle-ai/us, tenstorrent/fp8, morph/fp8, wafer/mxfp4, fireworks/spot/flex, stepfun/fp8, cloudflare, deepinfra/fp8/flex, baidu/fp8, relace/fp4, inference-net/us, inference-net/fp8, particle-ai/global, deepinfra/fp8, reka, primalabs, streamlake/fp8, river, fireworks/flex, pareto-inference/fp8, fireworks/spot, siliconflow/fp8, makora/fp8, alibaba, venice/fp8, inceptron/fp4, doubleword/fp8, primeintellect, digitalocean, ionstream, crusoe/fp8, fireworks/us/spot, featherless/fp8, baseten, modal, google-vertex/global, nebius/fp4, coreweave/fp8, near-ai, mistral/fp8, fireworks, parasail/fp8, deepseek, fireworks/us, modal/fast, crusoe/fp8/fast, particle-ai/us/fast, morph/fast, baseten/fast. Prompts with no plurality (excluded from exact match): 0.

## mistral-large-4-0 (`mistralai/mistral-large-4-0`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mistral/zdr | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 33.3 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 2 | 2929.0 | 0.0113 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: mistral/zdr. Prompts with no plurality (excluded from exact match): 0.

## glm-5.3-flash (`z-ai/glm-5.3-flash`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cohere/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 533.0 | 0.0004 |
| darkbloom/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2189.0 | 0.0003 |
| fireworks/us | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 468.0 | 0.0004 |
| kt | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 659.0 | 0.0006 |
| morph/turbo | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 532.0 | 0.0020 |
| nebius/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 962.0 | 0.0008 |
| parasail/fast | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 540.0 | 0.0009 |
| sail-research/us | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2936.0 | 0.0009 |
| venice | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 816.0 | 0.0008 |
| wafer/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 767.0 | 0.0003 |
| baseten/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 606.0 | 0.0008 |
| coreweave/nvfp4 | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 602.0 | 0.0006 |
| crusoe/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 760.0 | 0.0006 |
| deepinfra/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 928.0 | 0.0008 |
| fireworks | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1461.0 | 0.0003 |
| fireworks/flex | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 762.0 | 0.0002 |
| fireworks/spot | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1044.0 | 0.0004 |
| fireworks/spot/flex | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 928.0 | 0.0002 |
| fireworks/us/spot | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 477.0 | 0.0006 |
| friendli/zdr | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 353.0 | 0.0008 |
| inference-net/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 790.0 | 0.0003 |
| inference-net/us | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 721.0 | 0.0005 |
| makora/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 479.0 | 0.0006 |
| mistral/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 672.0 | 0.0008 |
| modelrun/fp4 | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 470.0 | 0.0006 |
| near-ai/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 893.0 | 0.0005 |
| parasail/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 522.0 | 0.0008 |
| pareto-inference/nvfp4 | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1315.0 | 0.0003 |
| particle-ai/global | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 650.0 | 0.0005 |
| particle-ai/nvfp4 | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 363.0 | 0.0007 |
| particle-ai/nvfp4/fast | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 434.0 | 0.0020 |
| pearl-research/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 659.0 | 0.0004 |
| reka | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 799.0 | 0.0011 |
| relace/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1088.0 | 0.0002 |
| river | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1061.0 | 0.0006 |
| sail-research/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2888.0 | 0.0009 |
| siliconflow/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1727.0 | 0.0005 |
| z-ai/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1448.0 | 0.0008 |
| baidu/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3172.0 | 0.0008 |
| digitalocean | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 716.0 | 0.0006 |
| doubleword/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 587.0 | 0.0008 |
| inceptron/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 567.0 | 0.0006 |
| modal/fp4 | fp4 | no | 86.7 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 442.0 | 0.0008 |
| wafer/us | nvfp4 | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 66.7 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1501.0 | 0.0003 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, fireworks/spot/flex, wafer/us, pareto-inference/nvfp4, darkbloom/fp4, wafer/nvfp4, pearl-research/fp4, cohere/nvfp4, fireworks/spot, fireworks/flex, near-ai/fp8, particle-ai/global, siliconflow/fp8, particle-ai/nvfp4, fireworks/us/spot, digitalocean, inference-net/us, inference-net/fp4, kt, coreweave/nvfp4, river, crusoe/fp4, inceptron/fp8, makora/fp4, modelrun/fp4, baidu/fp8, doubleword/fp4, mistral/fp8, nebius/fp4, modal/fp4, fireworks, friendli/zdr, parasail/fp8, baseten/fp8, venice, deepinfra/fp4, z-ai/fp8, sail-research/us, sail-research/fp4, parasail/fast, fireworks/us, reka, morph/turbo, particle-ai/nvfp4/fast. Prompts with no plurality (excluded from exact match): 0.

## gemma-4-31b-it (`google/gemma-4-31b-it`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| amazon-bedrock/us-east-2 | unknown | no | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 469.0 | 0.0007 |
| crusoe | unknown | yes | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 452.0 | 0.0007 |
| makora/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 331.0 | 0.0006 |
| open-inference/bf16 | bf16 | yes | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 949.0 | 0.0005 |
| coreweave/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 448.0 | 0.0005 |
| deepinfra/fp8/flex | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1217.0 | 0.0007 |
| friendli/zdr | unknown | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 379.0 | 0.0007 |
| primeintellect/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 508.0 | 0.0008 |
| sambanova | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 8396.0 | 0.0018 |
| parasail/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 6.70 | 0 | 0 | 774.0 | 0.0006 |
| siliconflow/fp8 | fp8 | no | 90.9 | 11 | 0 | 1.00 | 0.00 | 100.0 | 50.0 | 100.0 | 100.0 | 26.7 | 0 | 0 | 990.0 | 0.0025 |
| deepinfra/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 513.0 | 0.0009 |
| deepinfra/fp8/priority | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 509.0 | 0.0013 |
| deepinfra/turbo | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 674.0 | 0.0007 |
| kt | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 800.0 | 0.0005 |
| modal | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 587.0 | 0.0011 |
| inferact-vllm/nvfp4 | nvfp4 | yes | 73.3 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 405.0 | 0.0006 |
| akashml/fp4 | fp4 | yes | 66.7 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 497.0 | 0.0008 |
| chutes/fp4 | fp4 | yes | 66.7 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2065.0 | 0.0005 |
| nextbit/fp4 | fp4 | yes | 66.7 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 572.0 | 0.0006 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: chutes/fp4, open-inference/bf16, kt, coreweave/fp4, inferact-vllm/nvfp4, makora/fp8, nextbit/fp4, deepinfra/turbo, amazon-bedrock/us-east-2, crusoe, friendli/zdr, parasail/fp8, deepinfra/fp8/flex, akashml/fp4, primeintellect/fp8, deepinfra/fp8, deepinfra/fp8/priority, modal, sambanova, siliconflow/fp8. Prompts with no plurality (excluded from exact match): 0.

## mimo-v2.6-pro (`xiaomi/mimo-v2.6-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 499.0 | 0.0017 |
| xiaomi/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1682.0 | 0.0019 |
| primalabs/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 397.0 | 0.0115 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: deepinfra/fp8, xiaomi/fp8, primalabs/fp8. Prompts with no plurality (excluded from exact match): 0.

## Footer

- Rows: 2295; errors 21; misrouted 0; truncated (finish_reason length) 11; skipped by runtime budget stop 0.
- Prompts kept 15 of 15; dropped for budget: 0 ().
- Estimate before sending: $0.4304; billed: $0.1837; cap $2.0; runtime budget stop: False.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
