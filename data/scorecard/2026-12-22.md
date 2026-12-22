# Bitdepth scorecard 2026-12-22

Run `2026-12-22-live`, source `live`, started 2026-12-22T15:04:09Z, finished 2026-12-22T15:20:07Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cerebras/fp16 | fp16 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 286.0 | 0.0028 |
| deepinfra/bf16 | bf16 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 2592.0 | 0.0004 |
| baseten/fp4 | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 448.0 | 0.0008 |
| baseten/fp4/us | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 491.0 | 0.0009 |
| crusoe/bf16 | bf16 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 562.0 | 0.0006 |
| groq | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 350.0 | 0.0022 |
| parasail/fast | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 456.0 | 0.0016 |
| parasail/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 520.0 | 0.0014 |
| sambanova | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 13498.0 | 0.0021 |
| amazon-bedrock/eu-west-1 | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1042.0 | 0.0018 |
| digitalocean | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1297.0 | 0.0007 |
| amazon-bedrock | unknown | no | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 382.0 | 0.0015 |
| google-vertex/global | unknown | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 530.0 | 0.0007 |
| near-ai/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1438.0 | 0.0003 |
| nebius/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 584.0 | 0.0014 |
| coreweave/fp4 | fp4 | yes | 73.3 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1401.0 | 0.0004 |
| primeintellect/fp4 | fp4 | yes | 73.3 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 658.0 | 0.0007 |
| siliconflow/fp8 | fp8 | no | 40.0 | 15 | 0 | 1.00 | 66.7 | 0.00 | 33.3 | 100.0 | 33.3 | 0.00 | 0 | 0 | 1697.0 | 0.0016 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 0.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| alibaba/fp8 | fp8 | yes | 93.3 | 15 | 11 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1665.0 | 0.0062 |
| deepinfra/fp8 | fp8 | yes | 93.3 | 15 | 8 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 902.0 | 0.0057 |
| baidu/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1233.0 | 0.0039 |
| deepinfra/fp8/flex | fp8 | yes | 86.7 | 15 | 4.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1592.0 | 0.0032 |
| streamlake/fp8 | fp8 | no | 86.7 | 15 | 14.5 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2225.0 | 0.0021 |
| azure/us | unknown | no | 73.3 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1075.0 | 0.0083 |
| deepinfra/fp8/priority | fp8 | yes | 73.3 | 15 | 4.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 767.0 | 0.0058 |
| relace/fp4 | fp4 | no | 73.3 | 15 | 6.50 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 696.0 | 0.0037 |
| siliconflow/fp8 | fp8 | no | 53.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1984.0 | 0.0039 |
| alibaba/fp8/us-east-1 | fp8 | yes | 46.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1575.0 | 0.0067 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: baidu/fp8, relace/fp4, streamlake/fp8, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/fp8/us-east-1, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 0.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| modal | unknown | no | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 595.0 | 0.0012 |
| particle-ai/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 564.0 | 0.0005 |
| anyscale | unknown | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 567.0 | 0.0007 |
| cloudflare | unknown | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 939.0 | 0.0003 |
| coreweave/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 456.0 | 0.0010 |
| crusoe/fp8/fast | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 462.0 | 0.0018 |
| deepinfra/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 425.0 | 0.0004 |
| deepinfra/fp8/flex | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 647.0 | 0.0003 |
| fireworks/spot/flex | unknown | no | 93.3 | 15 | 20 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 453.0 | 0.0004 |
| fireworks/ultrafast | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 399.0 | 0.0058 |
| fireworks/us | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 434.0 | 0.0007 |
| fireworks/us/spot | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 488.0 | 0.0011 |
| inference-net/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 387.0 | 0.0003 |
| inference-net/us | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 365.0 | 0.0004 |
| parasail/fp8 | fp8 | yes | 93.3 | 15 | 20 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 403.0 | 0.0014 |
| river | unknown | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 619.0 | 0.0006 |
| sail-research/fp4/us | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 823.0 | 0.0004 |
| wafer/mxfp4 | mxfp4 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 394.0 | 0.0004 |
| alibaba | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 822.0 | 0.0004 |
| ambient/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 775.0 | 0.0002 |
| baseten/fast | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 322.0 | 0.0027 |
| confidential-ai/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1035.0 | 0.0016 |
| crusoe/fp8 | fp8 | yes | 86.7 | 15 | 1.00 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 531.0 | 0.0011 |
| digitalocean | unknown | no | 86.7 | 15 | 10.0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 542.0 | 0.0010 |
| doubleword/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 456.0 | 0.0005 |
| fireworks | unknown | no | 86.7 | 15 | 10.0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 985.0 | 0.0004 |
| fireworks/flex | unknown | no | 86.7 | 15 | 1.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 467.0 | 0.0002 |
| fireworks/spot | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 908.0 | 0.0007 |
| google-vertex/global | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 470.0 | 0.0014 |
| inceptron/fp4 | fp4 | yes | 86.7 | 15 | 10.0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 586.0 | 0.0013 |
| inworld/us | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 618.0 | 0.0015 |
| mistral/fp8 | fp8 | yes | 86.7 | 15 | 10.0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 549.0 | 0.0014 |
| modal/fast | unknown | no | 86.7 | 15 | 10.0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 400.0 | 0.0026 |
| primeintellect | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 483.0 | 0.0007 |
| sail-research/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 874.0 | 0.0003 |
| streamlake/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1656.0 | 0.0004 |
| venice/fp8 | fp8 | no | 86.7 | 15 | 10.0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 592.0 | 0.0007 |
| wafer/us | mxfp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 536.0 | 0.0003 |
| near-ai | unknown | no | 85.7 | 14 | 2.50 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 6.70 | 0 | 0 | 2540.5 | 0.0014 |
| baseten | unknown | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 454.0 | 0.0009 |
| baseten/us | unknown | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 372.0 | 0.0011 |
| cohere/fp8 | fp8 | yes | 80.0 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 501.0 | 0.0001 |
| hyperbolic/fp8 | fp8 | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 885.0 | 0.0003 |
| modelrun/fp4 | fp4 | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 676.0 | 0.0003 |
| nebius/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 465.0 | 0.0016 |
| particle-ai/fp8/fast | fp8 | yes | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 350.0 | 0.0027 |
| pearl-research/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 778.0 | 0.0003 |
| relace | unknown | no | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 645.0 | 0.0002 |
| relace/prime | unknown | no | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 645.0 | 0.0002 |
| siliconflow/fp8 | fp8 | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2825.0 | 0.0007 |
| stepfun/fp8 | fp8 | no | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 706.0 | 0.0003 |
| tenstorrent/fp8 | fp8 | yes | 76.9 | 13 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 13.3 | 0 | 0 | 1216.0 | 0.0002 |
| baidu/fp8 | fp8 | no | 73.3 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3041.0 | 0.0005 |
| reka | unknown | no | 73.3 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 397.0 | 0.0005 |
| mistral/contributor | fp8 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/prime, wafer/us, ambient/fp4, cohere/fp8, pearl-research/fp4, particle-ai/fp8, tenstorrent/fp8, modelrun/fp4, wafer/mxfp4, hyperbolic/fp8, inference-net/us, inference-net/fp8, fireworks/spot/flex, stepfun/fp8, cloudflare, deepinfra/fp8/flex, sail-research/fp4/us, sail-research/fp4, streamlake/fp8, alibaba, baidu/fp8, deepinfra/fp8, relace, reka, doubleword/fp8, river, venice/fp8, primeintellect, anyscale, fireworks/flex, fireworks/spot, siliconflow/fp8, digitalocean, crusoe/fp8, fireworks/us/spot, baseten/us, baseten, mistral/contributor, modal, coreweave/fp8, inceptron/fp4, inworld/us, confidential-ai/fp8, google-vertex/global, nebius/fp4, near-ai, mistral/fp8, fireworks, parasail/fp8, fireworks/us, modal/fast, crusoe/fp8/fast, particle-ai/fp8/fast, baseten/fast, fireworks/ultrafast. Prompts with no plurality (excluded from exact match): 0.

## mistral-large-4-0 (`mistralai/mistral-large-4-0`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mistral/zdr | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 0.00 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 3 | 2579.0 | 0.0110 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: mistral/zdr. Prompts with no plurality (excluded from exact match): 0.

## glm-5.3-flash (`z-ai/glm-5.3-flash`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baidu/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2653.0 | 0.0007 |
| cohere/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 509.0 | 0.0004 |
| deepinfra/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 731.0 | 0.0008 |
| digitalocean | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 609.0 | 0.0005 |
| doubleword/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 771.0 | 0.0005 |
| fireworks | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2005.0 | 0.0003 |
| fireworks/flex | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 907.0 | 0.0002 |
| fireworks/spot/flex | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 850.0 | 0.0002 |
| inference-net/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 565.0 | 0.0005 |
| inference-net/us | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 707.0 | 0.0006 |
| makora/fp4 | fp4 | yes | 100.0 | 5 | n/a | 1.00 | 100.0 | n/a | 100.0 | 100.0 | 100.0 | 66.7 | 0 | 0 | 2746.0 | 0.0003 |
| mistral/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 741.0 | 0.0008 |
| near-ai/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1517.0 | 0.0005 |
| parasail/fast | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 477.0 | 0.0009 |
| pareto-inference/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3844.0 | 0.0003 |
| perplexity | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 414.0 | 0.0005 |
| reka | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 457.0 | 0.0011 |
| siliconflow/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2011.0 | 0.0005 |
| streamlake/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1563.0 | 0.0004 |
| wafer/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 852.0 | 0.0004 |
| baseten/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 556.0 | 0.0010 |
| coreweave/nvfp4 | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 567.0 | 0.0006 |
| crusoe/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 742.0 | 0.0006 |
| dekallm | unknown | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 888.0 | 0.0006 |
| fireworks/spot | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1555.0 | 0.0004 |
| fireworks/us | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 523.0 | 0.0004 |
| fireworks/us/spot | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 570.0 | 0.0006 |
| friendli | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 475.0 | 0.0008 |
| hyperbolic/zdr/bf16 | bf16 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2367.0 | 0.0003 |
| inceptron/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 808.0 | 0.0008 |
| inworld/us | unknown | no | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 445.0 | 0.0008 |
| kt/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 863.0 | 0.0004 |
| modelrun/fp4 | fp4 | no | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 544.0 | 0.0008 |
| nebius/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 827.0 | 0.0007 |
| parasail/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 579.0 | 0.0007 |
| particle-ai/nvfp4/fast | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 413.0 | 0.0020 |
| particle-ai/nvfp4/us | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 496.0 | 0.0007 |
| pearl-research/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 962.0 | 0.0004 |
| river | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 915.0 | 0.0006 |
| sail-research/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2519.0 | 0.0008 |
| sail-research/us | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2626.0 | 0.0009 |
| wafer/us | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 930.0 | 0.0003 |
| z-ai/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1486.0 | 0.0008 |
| modal/fp4 | fp4 | no | 62.5 | 8 | 0 | 1.00 | 0.00 | 100.0 | 0.00 | 100.0 | 100.0 | 46.7 | 0 | 0 | 559.5 | 0.0005 |
| mistral/contributor | fp8 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: fireworks/spot/flex, wafer/us, pareto-inference/nvfp4, hyperbolic/zdr/bf16, wafer/nvfp4, pearl-research/fp4, cohere/nvfp4, fireworks/spot, fireworks/flex, kt/fp8, near-ai/fp8, streamlake/fp8, perplexity, digitalocean, doubleword/fp4, siliconflow/fp8, dekallm, particle-ai/nvfp4/us, fireworks/us/spot, coreweave/nvfp4, mistral/contributor, river, crusoe/fp4, inference-net/us, inference-net/fp4, makora/fp4, inworld/us, modelrun/fp4, baidu/fp8, mistral/fp8, nebius/fp4, modal/fp4, fireworks, friendli, parasail/fp8, deepinfra/fp4, z-ai/fp8, inceptron/fp8, sail-research/us, sail-research/fp4, parasail/fast, baseten/fp8, fireworks/us, reka, particle-ai/nvfp4/fast. Prompts with no plurality (excluded from exact match): 0.

## gemma-4-31b-it (`google/gemma-4-31b-it`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| crusoe | unknown | yes | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 949.0 | 0.0007 |
| deepinfra/fp8/priority | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 635.0 | 0.0013 |
| friendli | unknown | yes | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 473.0 | 0.0007 |
| parasail/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 466.0 | 0.0007 |
| amazon-bedrock/us-east-2 | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 462.0 | 0.0007 |
| coreweave/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 365.0 | 0.0005 |
| deepinfra/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 465.0 | 0.0009 |
| deepinfra/fp8/flex | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1213.0 | 0.0007 |
| featherless/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1808.0 | 0.0005 |
| inworld/us | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 361.0 | 0.0006 |
| nextbit/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 465.0 | 0.0006 |
| open-inference/bf16 | bf16 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 691.0 | 0.0005 |
| primeintellect/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 444.0 | 0.0008 |
| sambanova | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 8696.0 | 0.0018 |
| siliconflow/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 882.0 | 0.0029 |
| akashml/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 445.0 | 0.0008 |
| chutes/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1324.0 | 0.0006 |
| deepinfra/turbo | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 374.0 | 0.0007 |
| modal | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 282.0 | 0.0011 |
| modelrun/fp4 | fp4 | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 720.0 | 0.0006 |
| kt/nvfp4 | nvfp4 | no | 73.3 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 586.0 | 0.0005 |
| inferact-vllm/openrouter | nvfp4 | yes | 60.0 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 366.0 | 0.0009 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: open-inference/bf16, kt/nvfp4, coreweave/fp4, featherless/fp8, chutes/fp4, nextbit/fp4, modelrun/fp4, inworld/us, deepinfra/turbo, amazon-bedrock/us-east-2, crusoe, friendli, parasail/fp8, deepinfra/fp8/flex, primeintellect/fp8, akashml/fp4, deepinfra/fp8, inferact-vllm/openrouter, deepinfra/fp8/priority, modal, sambanova, siliconflow/fp8. Prompts with no plurality (excluded from exact match): 0.

## mimo-v2.6-pro (`xiaomi/mimo-v2.6-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 518.0 | 0.0017 |
| inworld | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 756.0 | 0.0019 |
| primalabs/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 753.0 | 0.0069 |
| xiaomi/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1631.0 | 0.0019 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: deepinfra/fp8, inworld, xiaomi/fp8, primalabs/fp8. Prompts with no plurality (excluded from exact match): 0.

## Footer

- Rows: 2325; errors 50; misrouted 0; truncated (finish_reason length) 9; skipped by runtime budget stop 0.
- Prompts kept 15 of 15; dropped for budget: 0 ().
- Estimate before sending: $0.4417; billed: $0.1894; cap $2.0; runtime budget stop: False.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
