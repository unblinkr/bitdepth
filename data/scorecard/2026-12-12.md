# Bitdepth scorecard 2026-12-12

Run `2026-12-12-live`, source `live`, started 2026-12-12T00:34:35Z, finished 2026-12-12T00:46:03Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/bf16 | bf16 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 3377.0 | 0.0004 |
| digitalocean | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 2502.0 | 0.0008 |
| cerebras/fp16 | fp16 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 285.0 | 0.0026 |
| crusoe/bf16 | bf16 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 382.0 | 0.0005 |
| groq | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 264.0 | 0.0023 |
| sambanova | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1146.0 | 0.0018 |
| amazon-bedrock/eu-west-1 | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 684.0 | 0.0018 |
| baseten/fp4 | fp4 | no | 86.7 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 1 | 430.0 | 0.0011 |
| baseten/fp4/us | fp4 | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 439.0 | 0.0011 |
| coreweave/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 637.0 | 0.0004 |
| nebius/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 1 | 428.0 | 0.0017 |
| primeintellect/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 392.0 | 0.0008 |
| amazon-bedrock | unknown | no | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 387.0 | 0.0015 |
| google-vertex/global | unknown | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 1 | 612.0 | 0.0010 |
| near-ai/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2819.0 | 0.0003 |
| parasail/fast | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 475.0 | 0.0019 |
| parasail/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 516.0 | 0.0016 |
| siliconflow/fp8 | fp8 | no | 53.3 | 15 | 0 | 1.00 | 100.0 | 0.00 | 0.00 | 100.0 | 66.7 | 0.00 | 0 | 0 | 1287.0 | 0.0016 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 0.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| relace/fp4 | fp4 | no | 93.3 | 15 | 10 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 573.0 | 0.0023 |
| deepinfra/fp8/flex | fp8 | yes | 80.0 | 15 | 8 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1311.0 | 0.0035 |
| streamlake/fp8 | fp8 | no | 80.0 | 15 | 1 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2349.0 | 0.0010 |
| alibaba/fp8 | fp8 | yes | 73.3 | 15 | 0.50 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1570.0 | 0.0061 |
| azure/us | unknown | no | 73.3 | 15 | 1.50 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1027.0 | 0.0083 |
| deepinfra/fp8/priority | fp8 | yes | 73.3 | 15 | 0.50 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 725.0 | 0.0057 |
| baidu/fp8 | fp8 | no | 66.7 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1198.0 | 0.0019 |
| deepinfra/fp8 | fp8 | yes | 66.7 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 889.0 | 0.0050 |
| siliconflow/fp8 | fp8 | no | 66.7 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1569.0 | 0.0037 |
| alibaba/fp8/us-east-1 | fp8 | yes | 46.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1217.0 | 0.0066 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: baidu/fp8, relace/fp4, streamlake/fp8, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/fp8/us-east-1, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 0.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| alibaba | unknown | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 648.0 | 0.0008 |
| cloudflare | unknown | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 713.0 | 0.0003 |
| river | unknown | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 637.0 | 0.0005 |
| wafer/mxfp4 | mxfp4 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 368.0 | 0.0002 |
| ambient/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1390.0 | 0.0003 |
| baseten | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 405.0 | 0.0017 |
| cohere/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 566.0 | 0.0002 |
| coreweave/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 316.0 | 0.0010 |
| crusoe/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 586.0 | 0.0010 |
| deepinfra/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 414.0 | 0.0004 |
| deepinfra/fp8/flex | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3574.0 | 0.0003 |
| digitalocean | unknown | no | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 559.0 | 0.0009 |
| fireworks/flex | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1054.0 | 0.0002 |
| fireworks/spot | unknown | no | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 617.0 | 0.0007 |
| fireworks/spot/flex | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1108.0 | 0.0003 |
| fireworks/us | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 377.0 | 0.0006 |
| fireworks/us/spot | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 353.0 | 0.0010 |
| inceptron/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 460.0 | 0.0008 |
| inference-net/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 458.0 | 0.0003 |
| inference-net/us | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 498.0 | 0.0005 |
| makora/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 777.0 | 0.0007 |
| mistral/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 532.0 | 0.0013 |
| modal/fast | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 369.0 | 0.0022 |
| morph/fast | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 335.0 | 0.0020 |
| morph/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 445.0 | 0.0004 |
| pareto-inference/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1262.0 | 0.0004 |
| particle-ai/global | unknown | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 853.0 | 0.0004 |
| particle-ai/us/fast | unknown | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 338.0 | 0.0027 |
| primalabs | unknown | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 577.0 | 0.0005 |
| primeintellect | unknown | no | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 503.0 | 0.0009 |
| sail-research/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 709.0 | 0.0001 |
| sail-research/fp4/us | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 616.0 | 0.0002 |
| siliconflow/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 837.0 | 0.0007 |
| stepfun/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 858.0 | 0.0005 |
| venice/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 988.0 | 0.0008 |
| wafer/us | mxfp4 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 342.0 | 0.0003 |
| baseten/fast | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 352.0 | 0.0027 |
| doubleword/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 445.0 | 0.0012 |
| featherless/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1873.0 | 0.0010 |
| fireworks | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 672.0 | 0.0004 |
| google-vertex/global | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 476.0 | 0.0013 |
| modal | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 475.0 | 0.0012 |
| nebius/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 476.0 | 0.0013 |
| parasail/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 440.0 | 0.0013 |
| particle-ai/us | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 449.0 | 0.0005 |
| particle-ai/us/flex | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 309.0 | 0.0004 |
| reka | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 473.0 | 0.0005 |
| streamlake/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1250.0 | 0.0004 |
| crusoe/fp8/fast | fp8 | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 617.0 | 0.0026 |
| ionstream | unknown | yes | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 444.0 | 0.0009 |
| pearl-research/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 824.0 | 0.0003 |
| relace/fp4 | fp4 | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 741.0 | 0.0004 |
| tenstorrent/fp8 | fp8 | yes | 80.0 | 15 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 964.0 | 0.0002 |
| baidu/fp8 | fp8 | no | 73.3 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 649.0 | 0.0008 |
| near-ai | unknown | no | 73.3 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1699.0 | 0.0014 |
| deepseek | unknown | no | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: sail-research/fp4/us, sail-research/fp4, wafer/us, particle-ai/us/flex, ambient/fp4, cohere/fp8, pearl-research/fp4, particle-ai/us, tenstorrent/fp8, morph/fp8, wafer/mxfp4, fireworks/spot/flex, pareto-inference/fp8, cloudflare, deepinfra/fp8/flex, relace/fp4, inference-net/us, inference-net/fp8, streamlake/fp8, particle-ai/global, deepinfra/fp8, reka, primalabs, stepfun/fp8, river, baidu/fp8, fireworks/flex, fireworks/spot, siliconflow/fp8, deepseek, makora/fp8, alibaba, venice/fp8, inceptron/fp4, primeintellect, digitalocean, ionstream, crusoe/fp8, fireworks/us/spot, featherless/fp8, modal, doubleword/fp8, google-vertex/global, nebius/fp4, coreweave/fp8, near-ai, mistral/fp8, fireworks, parasail/fp8, baseten, fireworks/us, modal/fast, crusoe/fp8/fast, particle-ai/us/fast, morph/fast, baseten/fast. Prompts with no plurality (excluded from exact match): 0.

## mistral-large-4-0 (`mistralai/mistral-large-4-0`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mistral/zdr | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 66.7 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 3059.0 | 0.0097 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: mistral/zdr. Prompts with no plurality (excluded from exact match): 0.

## glm-5.3-flash (`z-ai/glm-5.3-flash`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| crusoe/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 889.0 | 0.0006 |
| darkbloom/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2049.0 | 0.0003 |
| deepinfra/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 741.0 | 0.0007 |
| fireworks | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 492.0 | 0.0002 |
| fireworks/spot | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 540.0 | 0.0004 |
| fireworks/spot/flex | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 590.0 | 0.0002 |
| inference-net/us | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 582.0 | 0.0005 |
| makora/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 497.0 | 0.0006 |
| mistral/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 694.0 | 0.0008 |
| modelrun/fp4 | fp4 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 497.0 | 0.0007 |
| particle-ai/global | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 665.0 | 0.0005 |
| venice | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 687.0 | 0.0008 |
| baseten/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 705.0 | 0.0008 |
| cohere/nvfp4 | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 528.0 | 0.0004 |
| coreweave/nvfp4 | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 644.0 | 0.0006 |
| doubleword/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1933.0 | 0.0008 |
| fireworks/flex | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 621.0 | 0.0002 |
| fireworks/us | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 640.0 | 0.0003 |
| fireworks/us/spot | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 728.0 | 0.0006 |
| friendli/zdr | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 399.0 | 0.0008 |
| inceptron/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 469.0 | 0.0006 |
| inference-net/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 542.0 | 0.0005 |
| modal/fp4 | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 396.0 | 0.0007 |
| near-ai/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1658.0 | 0.0005 |
| nebius/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 832.0 | 0.0008 |
| parasail/fast | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 449.0 | 0.0009 |
| parasail/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 522.0 | 0.0007 |
| pareto-inference/nvfp4 | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1081.0 | 0.0003 |
| particle-ai/nvfp4 | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 358.0 | 0.0007 |
| particle-ai/nvfp4/fast | nvfp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 402.0 | 0.0020 |
| reka | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 368.0 | 0.0011 |
| relace/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 983.0 | 0.0002 |
| river | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 821.0 | 0.0006 |
| sail-research/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3387.0 | 0.0009 |
| sail-research/us | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2980.0 | 0.0009 |
| z-ai/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1396.0 | 0.0008 |
| baidu/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2332.0 | 0.0007 |
| digitalocean | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 529.0 | 0.0006 |
| kt | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1186.0 | 0.0006 |
| siliconflow/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1446.0 | 0.0006 |
| wafer/us | nvfp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 455.0 | 0.0002 |
| wafer/nvfp4 | nvfp4 | yes | 80.0 | 15 | 0 | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 569.0 | 0.0004 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, fireworks/spot/flex, wafer/us, pareto-inference/nvfp4, darkbloom/fp4, wafer/nvfp4, cohere/nvfp4, fireworks/spot, fireworks/flex, near-ai/fp8, particle-ai/global, siliconflow/fp8, particle-ai/nvfp4, fireworks/us/spot, digitalocean, inference-net/us, inference-net/fp4, kt, coreweave/nvfp4, river, crusoe/fp4, inceptron/fp8, makora/fp4, modelrun/fp4, baidu/fp8, doubleword/fp4, mistral/fp8, nebius/fp4, modal/fp4, fireworks, friendli/zdr, parasail/fp8, baseten/fp8, venice, deepinfra/fp4, z-ai/fp8, sail-research/us, sail-research/fp4, parasail/fast, fireworks/us, reka, particle-ai/nvfp4/fast. Prompts with no plurality (excluded from exact match): 0.

## gemma-4-31b-it (`google/gemma-4-31b-it`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| amazon-bedrock/us-east-2 | unknown | no | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 555.0 | 0.0007 |
| deepinfra/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 449.0 | 0.0008 |
| deepinfra/fp8/flex | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1126.0 | 0.0007 |
| crusoe | unknown | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 333.0 | 0.0007 |
| deepinfra/fp8/priority | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 535.0 | 0.0013 |
| friendli/zdr | unknown | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 267.0 | 0.0007 |
| makora/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 386.0 | 0.0006 |
| open-inference/bf16 | bf16 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 770.0 | 0.0005 |
| primeintellect/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 583.0 | 0.0008 |
| coreweave/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 424.0 | 0.0005 |
| parasail/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 578.0 | 0.0007 |
| sambanova | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1443.0 | 0.0018 |
| siliconflow/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 936.0 | 0.0029 |
| chutes/fp4 | fp4 | yes | 80.0 | 15 | 5 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3012.0 | 0.0004 |
| deepinfra/turbo | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 371.0 | 0.0007 |
| modal | unknown | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 66.7 | 0.00 | 0 | 1 | 239.0 | 0.0012 |
| nextbit/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 420.0 | 0.0006 |
| inferact-vllm/nvfp4 | nvfp4 | yes | 73.3 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 566.0 | 0.0006 |
| kt | unknown | no | 73.3 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 631.0 | 0.0005 |
| akashml/fp4 | fp4 | yes | 60.0 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 343.0 | 0.0008 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: chutes/fp4, open-inference/bf16, kt, coreweave/fp4, inferact-vllm/nvfp4, makora/fp8, nextbit/fp4, deepinfra/turbo, amazon-bedrock/us-east-2, crusoe, friendli/zdr, parasail/fp8, deepinfra/fp8/flex, akashml/fp4, primeintellect/fp8, deepinfra/fp8, deepinfra/fp8/priority, modal, sambanova, siliconflow/fp8. Prompts with no plurality (excluded from exact match): 0.

## mimo-v2.6-pro (`xiaomi/mimo-v2.6-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 66.7 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 677.0 | 0.0017 |
| primalabs/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 591.0 | 0.0114 |
| xiaomi/fp8 | fp8 | no | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1925.0 | 0.0019 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: deepinfra/fp8, xiaomi/fp8, primalabs/fp8. Prompts with no plurality (excluded from exact match): 1.

## Footer

- Rows: 2250; errors 15; misrouted 0; truncated (finish_reason length) 9; skipped by runtime budget stop 0.
- Prompts kept 15 of 15; dropped for budget: 0 ().
- Estimate before sending: $0.4268; billed: $0.18; cap $2.0; runtime budget stop: False.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
