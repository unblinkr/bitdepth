# Bitdepth scorecard 2026-12-16

Run `2026-12-16-live`, source `live`, started 2026-12-16T02:59:00Z, finished 2026-12-16T03:11:48Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseten/fp4 | fp4 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 498.0 | 0.0011 |
| cerebras/fp16 | fp16 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 290.0 | 0.0026 |
| crusoe/bf16 | bf16 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 443.0 | 0.0005 |
| parasail/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 656.0 | 0.0014 |
| baseten/fp4/us | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 390.0 | 0.0012 |
| deepinfra/bf16 | bf16 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1445.0 | 0.0004 |
| digitalocean | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1469.0 | 0.0007 |
| groq | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 310.0 | 0.0023 |
| near-ai/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1076.0 | 0.0003 |
| nebius/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 517.0 | 0.0015 |
| parasail/fast | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 440.0 | 0.0016 |
| sambanova | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 2082.0 | 0.0018 |
| amazon-bedrock/eu-west-1 | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1053.0 | 0.0017 |
| coreweave/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1317.0 | 0.0004 |
| google-vertex/global | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 571.0 | 0.0009 |
| primeintellect/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 530.0 | 0.0007 |
| amazon-bedrock | unknown | no | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 329.0 | 0.0015 |
| siliconflow/fp8 | fp8 | no | 46.7 | 15 | 0.00 | 1.00 | 33.3 | 0.00 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1897.0 | 0.0016 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 0.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baidu/fp8 | fp8 | no | 86.7 | 15 | 20.5 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1297.0 | 0.0024 |
| alibaba/fp8 | fp8 | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1632.0 | 0.0060 |
| deepinfra/fp8/flex | fp8 | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1488.0 | 0.0040 |
| deepinfra/fp8/priority | fp8 | yes | 80.0 | 15 | 1 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1187.0 | 0.0056 |
| streamlake/fp8 | fp8 | no | 80.0 | 15 | 8 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1986.0 | 0.0013 |
| deepinfra/fp8 | fp8 | yes | 73.3 | 15 | 8.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1371.0 | 0.0044 |
| azure/us | unknown | no | 66.7 | 15 | 1 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1432.0 | 0.0083 |
| relace/fp4 | fp4 | no | 66.7 | 15 | 1 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1357.0 | 0.0026 |
| alibaba/fp8/us-east-1 | fp8 | yes | 40.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1352.0 | 0.0066 |
| siliconflow/fp8 | fp8 | no | 40.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1514.0 | 0.0038 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, baidu/fp8, streamlake/fp8, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/fp8/us-east-1, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 0.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseten | unknown | no | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 391.0 | 0.0013 |
| cohere/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 531.0 | 0.0002 |
| deepinfra/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 414.0 | 0.0004 |
| deepinfra/fp8/flex | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 614.0 | 0.0003 |
| digitalocean | unknown | no | 100.0 | 14 | n/a | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 621.0 | 0.0009 |
| fireworks | unknown | no | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1239.0 | 0.0004 |
| fireworks/us/spot | unknown | no | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 449.0 | 0.0010 |
| inference-net/us | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 448.0 | 0.0004 |
| mistral/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 618.0 | 0.0013 |
| parasail/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 380.0 | 0.0013 |
| venice/fp8 | fp8 | no | 100.0 | 14 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1203.0 | 0.0007 |
| wafer/us | mxfp4 | yes | 100.0 | 14 | n/a | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 320.0 | 0.0003 |
| alibaba | unknown | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 791.0 | 0.0008 |
| ambient/fp4 | fp4 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1019.0 | 0.0002 |
| anyscale | unknown | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 606.0 | 0.0005 |
| baseten/fast | unknown | no | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 437.0 | 0.0027 |
| confidential-ai/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 66.7 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 886.0 | 0.0014 |
| coreweave/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 376.0 | 0.0013 |
| crusoe/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 709.0 | 0.0010 |
| crusoe/fp8/fast | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 632.0 | 0.0017 |
| fireworks/flex | unknown | no | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 732.0 | 0.0007 |
| fireworks/spot | unknown | no | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1424.0 | 0.0007 |
| fireworks/us | unknown | no | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 490.0 | 0.0006 |
| google-vertex/global | unknown | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 485.0 | 0.0014 |
| hyperbolic/fp8 | fp8 | no | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 649.0 | 0.0007 |
| inceptron/fp4 | fp4 | yes | 92.9 | 14 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 530.0 | 0.0009 |
| inference-net/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 487.0 | 0.0003 |
| makora/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 401.0 | 0.0008 |
| modal | unknown | no | 92.9 | 14 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 674.0 | 0.0012 |
| modal/fast | unknown | no | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 405.0 | 0.0022 |
| morph/fast | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 425.0 | 0.0027 |
| near-ai | unknown | no | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 694.0 | 0.0013 |
| pareto-inference/fp8 | fp8 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 856.0 | 0.0007 |
| particle-ai/us | unknown | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 437.0 | 0.0005 |
| particle-ai/us/fast | unknown | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 439.0 | 0.0027 |
| primeintellect | unknown | no | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 359.0 | 0.0009 |
| reka | unknown | no | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 451.0 | 0.0005 |
| river | unknown | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 669.0 | 0.0005 |
| sail-research/fp4 | fp4 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 448.0 | 0.0003 |
| sail-research/fp4/us | fp4 | yes | 92.9 | 14 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 435.0 | 0.0004 |
| cloudflare | unknown | yes | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 822.0 | 0.0003 |
| doubleword/fp8 | fp8 | yes | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 446.0 | 0.0012 |
| ionstream | unknown | yes | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 470.0 | 0.0009 |
| morph/fp8 | fp8 | yes | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 495.0 | 0.0004 |
| nebius/fp4 | fp4 | yes | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 473.0 | 0.0013 |
| pearl-research/fp4 | fp4 | yes | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 698.0 | 0.0003 |
| primalabs | unknown | yes | 85.7 | 14 | 0.00 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 675.0 | 0.0005 |
| siliconflow/fp8 | fp8 | no | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1588.0 | 0.0007 |
| stepfun/fp8 | fp8 | no | 85.7 | 14 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 818.0 | 0.0003 |
| tenstorrent/fp8 | fp8 | yes | 85.7 | 14 | 0.00 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 911.0 | 0.0002 |
| wafer/mxfp4 | mxfp4 | yes | 85.7 | 14 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 379.0 | 0.0003 |
| baidu/fp8 | fp8 | no | 78.6 | 14 | 0 | 1.00 | 66.7 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 994.0 | 0.0004 |
| modelrun/fp4 | fp4 | no | 78.6 | 14 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 654.0 | 0.0003 |
| relace/fp4 | fp4 | no | 78.6 | 14 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 622.0 | 0.0003 |
| relace/prime | fp4 | no | 78.6 | 14 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 530.0 | 0.0002 |
| streamlake/fp8 | fp8 | no | 78.6 | 14 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1944.0 | 0.0005 |
| fireworks/spot/flex | unknown | no | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/prime, wafer/us, ambient/fp4, cohere/fp8, pearl-research/fp4, particle-ai/us, tenstorrent/fp8, morph/fp8, modelrun/fp4, wafer/mxfp4, inference-net/us, inference-net/fp8, fireworks/spot/flex, stepfun/fp8, cloudflare, deepinfra/fp8/flex, baidu/fp8, relace/fp4, sail-research/fp4/us, sail-research/fp4, deepinfra/fp8, reka, primalabs, streamlake/fp8, anyscale, river, hyperbolic/fp8, fireworks/flex, pareto-inference/fp8, fireworks/spot, siliconflow/fp8, makora/fp8, venice/fp8, inceptron/fp4, alibaba, primeintellect, digitalocean, ionstream, crusoe/fp8, fireworks/us/spot, modal, doubleword/fp8, confidential-ai/fp8, google-vertex/global, nebius/fp4, coreweave/fp8, near-ai, mistral/fp8, fireworks, baseten, parasail/fp8, fireworks/us, modal/fast, crusoe/fp8/fast, particle-ai/us/fast, morph/fast, baseten/fast. Prompts with no plurality (excluded from exact match): 1.

## mistral-large-4-0 (`mistralai/mistral-large-4-0`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mistral/zdr | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 33.3 | 100.0 | 100.0 | 66.7 | 0.00 | 0 | 2 | 3145.0 | 0.0100 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: mistral/zdr. Prompts with no plurality (excluded from exact match): 0.

## glm-5.3-flash (`z-ai/glm-5.3-flash`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coreweave/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 639.0 | 0.0006 |
| deepinfra/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 593.0 | 0.0007 |
| doubleword/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 669.0 | 0.0008 |
| fireworks/flex | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 550.0 | 0.0002 |
| friendli | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 392.0 | 0.0008 |
| hyperbolic/bf16 | bf16 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 980.0 | 0.0004 |
| inceptron/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 770.0 | 0.0007 |
| makora/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 610.0 | 0.0006 |
| pearl-research/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 853.0 | 0.0003 |
| reka | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 545.0 | 0.0011 |
| relace/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1300.0 | 0.0004 |
| river | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1103.0 | 0.0006 |
| sail-research/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3159.0 | 0.0009 |
| wafer/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 669.0 | 0.0003 |
| wafer/us | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1093.0 | 0.0002 |
| baseten/fp8 | fp8 | no | 93.3 | 15 | 1 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 624.0 | 0.0007 |
| cohere/nvfp4 | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 585.0 | 0.0004 |
| crusoe/fp4 | fp4 | yes | 93.3 | 15 | 2 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 759.0 | 0.0006 |
| fireworks | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 573.0 | 0.0002 |
| fireworks/spot | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 609.0 | 0.0004 |
| fireworks/us | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 515.0 | 0.0005 |
| fireworks/us/spot | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 455.0 | 0.0007 |
| mistral/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 723.0 | 0.0008 |
| modal/fp4 | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 352.0 | 0.0008 |
| modelrun/fp4 | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 713.0 | 0.0008 |
| morph/turbo | nvfp4 | yes | 93.3 | 15 | 2 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 518.0 | 0.0022 |
| near-ai/fp8 | fp8 | yes | 93.3 | 15 | 1 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1251.0 | 0.0005 |
| nebius/fp4 | fp4 | yes | 93.3 | 15 | 2 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1071.0 | 0.0008 |
| parasail/fast | fp4 | yes | 93.3 | 15 | 1 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 455.0 | 0.0009 |
| parasail/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 603.0 | 0.0007 |
| pareto-inference/nvfp4 | nvfp4 | yes | 93.3 | 15 | 1 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1858.0 | 0.0003 |
| particle-ai/nvfp4/fast | nvfp4 | yes | 93.3 | 15 | 2 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 405.0 | 0.0020 |
| particle-ai/nvfp4/us | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 573.0 | 0.0007 |
| sail-research/us | fp4 | yes | 93.3 | 15 | 1 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3340.0 | 0.0009 |
| siliconflow/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2577.0 | 0.0005 |
| z-ai/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1367.0 | 0.0007 |
| baidu/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2215.0 | 0.0008 |
| inference-net/fp4 | fp4 | yes | 86.7 | 15 | 0.50 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 705.0 | 0.0006 |
| fireworks/spot/flex | unknown | no | 85.7 | 14 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 6.70 | 0 | 1 | 562.0 | 0.0002 |
| digitalocean | unknown | no | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 682.0 | 0.0005 |
| inference-net/us | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 818.0 | 0.0006 |
| kt | unknown | no | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1460.0 | 0.0004 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: fireworks/spot/flex, wafer/us, pareto-inference/nvfp4, wafer/nvfp4, pearl-research/fp4, relace/fp4, cohere/nvfp4, fireworks/spot, fireworks/flex, kt, hyperbolic/bf16, near-ai/fp8, digitalocean, siliconflow/fp8, particle-ai/nvfp4/us, fireworks/us/spot, coreweave/nvfp4, river, crusoe/fp4, inference-net/us, inference-net/fp4, inceptron/fp8, makora/fp4, modelrun/fp4, baidu/fp8, doubleword/fp4, mistral/fp8, nebius/fp4, modal/fp4, fireworks, friendli, parasail/fp8, baseten/fp8, deepinfra/fp4, z-ai/fp8, sail-research/us, sail-research/fp4, parasail/fast, fireworks/us, reka, morph/turbo, particle-ai/nvfp4/fast. Prompts with no plurality (excluded from exact match): 0.

## gemma-4-31b-it (`google/gemma-4-31b-it`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| amazon-bedrock/us-east-2 | unknown | no | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 339.0 | 0.0007 |
| chutes/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1651.0 | 0.0005 |
| crusoe | unknown | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 439.0 | 0.0007 |
| deepinfra/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 358.0 | 0.0008 |
| deepinfra/fp8/flex | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 868.0 | 0.0007 |
| deepinfra/fp8/priority | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 288.0 | 0.0013 |
| friendli | unknown | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 239.0 | 0.0007 |
| makora/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 245.0 | 0.0006 |
| modal | unknown | no | 93.3 | 15 | 5 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 289.0 | 0.0011 |
| parasail/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 486.0 | 0.0007 |
| primeintellect/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 438.0 | 0.0008 |
| sambanova | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1491.0 | 0.0018 |
| open-inference/bf16 | bf16 | yes | 91.7 | 12 | 0 | 1.00 | 33.3 | 100.0 | 50.0 | 100.0 | 100.0 | 20.0 | 0 | 0 | 668.5 | 0.0004 |
| coreweave/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 305.0 | 0.0005 |
| deepinfra/turbo | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 413.0 | 0.0007 |
| siliconflow/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 761.0 | 0.0029 |
| akashml/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 553.0 | 0.0008 |
| kt | unknown | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 605.0 | 0.0005 |
| modelrun/fp4 | fp4 | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 432.0 | 0.0006 |
| nextbit/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 348.0 | 0.0006 |
| inferact-vllm/nvfp4 | nvfp4 | yes | 73.3 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 349.0 | 0.0008 |
| inferact-vllm/openrouter | nvfp4 | yes | 66.7 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 335.0 | 0.0009 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: chutes/fp4, open-inference/bf16, kt, coreweave/fp4, makora/fp8, nextbit/fp4, modelrun/fp4, deepinfra/turbo, amazon-bedrock/us-east-2, crusoe, friendli, parasail/fp8, deepinfra/fp8/flex, akashml/fp4, primeintellect/fp8, deepinfra/fp8, inferact-vllm/openrouter, inferact-vllm/nvfp4, deepinfra/fp8/priority, modal, sambanova, siliconflow/fp8. Prompts with no plurality (excluded from exact match): 0.

## mimo-v2.6-pro (`xiaomi/mimo-v2.6-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 610.0 | 0.0017 |
| primalabs/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 740.0 | 0.0102 |
| xiaomi/fp8 | fp8 | no | 92.9 | 14 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1705.0 | 0.0019 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: deepinfra/fp8, xiaomi/fp8, primalabs/fp8. Prompts with no plurality (excluded from exact match): 1.

## Footer

- Rows: 2295; errors 19; misrouted 0; truncated (finish_reason length) 15; skipped by runtime budget stop 0.
- Prompts kept 15 of 15; dropped for budget: 0 ().
- Estimate before sending: $0.4338; billed: $0.1839; cap $2.0; runtime budget stop: False.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
