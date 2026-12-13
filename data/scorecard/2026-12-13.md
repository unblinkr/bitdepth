# Bitdepth scorecard 2026-12-13

Run `2026-12-13-live`, source `live`, started 2026-12-13T02:59:19Z, finished 2026-12-13T03:52:15Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseten/fp4 | fp4 | no | 98.3 | 59 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 359.5 | 0.0034 |
| cerebras/fp16 | fp16 | yes | 98.3 | 59 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 266.0 | 0.0087 |
| parasail/fast | fp4 | yes | 98.3 | 59 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 432.5 | 0.0053 |
| baseten/fp4/us | fp4 | no | 96.6 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 355.0 | 0.0037 |
| crusoe/bf16 | bf16 | yes | 96.6 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 2 | 483.5 | 0.0019 |
| digitalocean | unknown | no | 96.6 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 2833.5 | 0.0025 |
| groq | unknown | yes | 96.6 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 282.0 | 0.0079 |
| nebius/fp4 | fp4 | yes | 96.6 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 475.0 | 0.0046 |
| sambanova | unknown | no | 96.6 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 15470.5 | 0.0060 |
| amazon-bedrock/eu-west-1 | unknown | no | 94.9 | 59 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 781.0 | 0.0052 |
| deepinfra/bf16 | bf16 | yes | 94.9 | 59 | 0 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1777.5 | 0.0013 |
| near-ai/fp4 | fp4 | yes | 94.9 | 59 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 807.5 | 0.0011 |
| amazon-bedrock | unknown | no | 93.2 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 355.5 | 0.0047 |
| coreweave/fp4 | fp4 | yes | 93.2 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 485.0 | 0.0012 |
| parasail/fp4 | fp4 | yes | 93.2 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 465.0 | 0.0044 |
| google-vertex/global | unknown | yes | 91.5 | 59 | 0 | 1.00 | 95.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 487.0 | 0.0027 |
| primeintellect/fp4 | fp4 | yes | 91.5 | 59 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 495.0 | 0.0024 |
| siliconflow/fp8 | fp8 | no | 61.0 | 59 | 0 | 1.00 | 70.0 | 0.00 | 50.0 | 100.0 | 90.0 | 0.00 | 0 | 0 | 1403.5 | 0.0061 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 1.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8/priority | fp8 | yes | 80.7 | 57 | 1 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 794.5 | 0.0241 |
| alibaba/fp8 | fp8 | yes | 78.9 | 57 | 20.0 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1925.5 | 0.0242 |
| deepinfra/fp8/flex | fp8 | yes | 78.9 | 57 | 0.50 | 1.00 | 100.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1331.5 | 0.0134 |
| streamlake/fp8 | fp8 | no | 78.9 | 57 | 8.00 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2458.5 | 0.0020 |
| relace/fp4 | fp4 | no | 77.2 | 57 | 4 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 846.0 | 0.0144 |
| deepinfra/fp8 | fp8 | yes | 75.4 | 57 | 2.50 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 832.5 | 0.0219 |
| baidu/fp8 | fp8 | no | 63.2 | 57 | 4 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1331.5 | 0.0036 |
| azure/us | unknown | no | 59.6 | 57 | 1 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1209.5 | 0.0327 |
| siliconflow/fp8 | fp8 | no | 57.9 | 57 | 3.50 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2226.0 | 0.0148 |
| alibaba/fp8/us-east-1 | fp8 | yes | 40.4 | 57 | 1.00 | 1.00 | 100.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1390.0 | 0.0263 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: baidu/fp8, streamlake/fp8, relace/fp4, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/fp8/us-east-1, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 3.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| doubleword/fp8 | fp8 | yes | 91.5 | 59 | 0 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 388.0 | 0.0030 |
| alibaba | unknown | yes | 89.8 | 59 | 0.00 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 8288.5 | 0.0031 |
| crusoe/fp8/fast | fp8 | yes | 89.8 | 59 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 647.5 | 0.0032 |
| particle-ai/us | unknown | yes | 89.8 | 59 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 295.0 | 0.0019 |
| primeintellect | unknown | no | 89.8 | 59 | 0.00 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 339.0 | 0.0032 |
| cloudflare | unknown | yes | 88.1 | 59 | 0 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 739.0 | 0.0013 |
| fireworks | unknown | no | 88.1 | 59 | 0 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 506.0 | 0.0017 |
| inference-net/us | fp8 | yes | 88.1 | 59 | 0 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 415.5 | 0.0022 |
| siliconflow/fp8 | fp8 | no | 88.1 | 59 | 0 | 1.00 | 70.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 998.5 | 0.0025 |
| baseten | unknown | no | 87.2 | 47 | 0.00 | 1.00 | 60.0 | 100.0 | 55.6 | 100.0 | 100.0 | 21.7 | 0 | 0 | 5382.0 | 0.0036 |
| fireworks/us | unknown | no | 86.4 | 59 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 330.0 | 0.0025 |
| fireworks/us/spot | unknown | no | 86.4 | 59 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 322.5 | 0.0039 |
| google-vertex/global | unknown | yes | 86.4 | 59 | 0.00 | 1.00 | 80.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 480.0 | 0.0054 |
| inference-net/fp8 | fp8 | yes | 86.4 | 59 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 490.0 | 0.0019 |
| makora/fp8 | fp8 | yes | 86.4 | 59 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 419.0 | 0.0028 |
| modal | unknown | no | 86.4 | 59 | 0.00 | 1.00 | 80.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 513.5 | 0.0044 |
| parasail/fp8 | fp8 | yes | 86.4 | 59 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1153.5 | 0.0050 |
| reka | unknown | no | 86.4 | 59 | 0.00 | 1.00 | 80.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 523.5 | 0.0018 |
| crusoe/fp8 | fp8 | yes | 84.7 | 59 | 0 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 575.5 | 0.0038 |
| particle-ai/us/fast | unknown | yes | 84.7 | 59 | 0 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 331.5 | 0.0108 |
| particle-ai/us/flex | unknown | yes | 84.7 | 59 | 0 | 1.00 | 60.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 265.5 | 0.0015 |
| wafer/us | mxfp4 | yes | 84.7 | 59 | 0 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 337.0 | 0.0013 |
| cohere/fp8 | fp8 | yes | 83.1 | 59 | 0.00 | 1.00 | 90.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 490.5 | 0.0011 |
| fireworks/spot/flex | unknown | no | 83.1 | 59 | 0.00 | 1.00 | 70.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 610.0 | 0.0014 |
| mistral/fp8 | fp8 | yes | 83.1 | 59 | 0.00 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 569.5 | 0.0053 |
| morph/fp8 | fp8 | yes | 83.1 | 59 | 0.00 | 1.00 | 80.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 362.5 | 0.0015 |
| pareto-inference/fp8 | fp8 | yes | 83.1 | 59 | 0.00 | 1.00 | 85.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 954.5 | 0.0014 |
| primalabs | unknown | yes | 83.1 | 59 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 639.0 | 0.0018 |
| sail-research/fp4 | fp4 | yes | 83.1 | 59 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 468.5 | 0.0006 |
| sail-research/fp4/us | fp4 | yes | 83.1 | 59 | 0.00 | 1.00 | 80.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 459.5 | 0.0008 |
| tenstorrent/fp8 | fp8 | yes | 83.1 | 59 | 0.00 | 1.00 | 80.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 832.5 | 0.0009 |
| wafer/mxfp4 | mxfp4 | yes | 83.1 | 59 | 0.00 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 374.5 | 0.0011 |
| modal/fast | unknown | no | 82.8 | 58 | 0.00 | 1.00 | 55.0 | 100.0 | 40.0 | 100.0 | 100.0 | 1.70 | 0 | 0 | 380.0 | 0.0078 |
| ambient/fp4 | fp4 | yes | 81.4 | 59 | 0 | 1.00 | 80.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 552.0 | 0.0010 |
| morph/fast | fp8 | yes | 81.4 | 59 | 0 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 388.0 | 0.0106 |
| baseten/fast | unknown | no | 80.7 | 57 | 0 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 3.30 | 0 | 0 | 308.5 | 0.0100 |
| coreweave/fp8 | fp8 | yes | 79.7 | 59 | 0.00 | 1.00 | 55.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 343.5 | 0.0047 |
| deepinfra/fp8 | fp8 | yes | 79.7 | 59 | 0.00 | 1.00 | 65.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 382.5 | 0.0015 |
| deepinfra/fp8/flex | fp8 | yes | 79.7 | 59 | 0.00 | 1.00 | 60.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 745.5 | 0.0012 |
| inceptron/fp4 | fp4 | yes | 79.7 | 59 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 461.5 | 0.0034 |
| particle-ai/global | unknown | yes | 79.7 | 59 | 0.00 | 1.00 | 85.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 588.5 | 0.0018 |
| digitalocean | unknown | no | 78.0 | 59 | 0 | 1.00 | 80.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 537.5 | 0.0036 |
| featherless/fp8 | fp8 | yes | 78.0 | 59 | 0 | 1.00 | 55.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2240.5 | 0.0037 |
| fireworks/flex | unknown | no | 78.0 | 59 | 0 | 1.00 | 70.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 600.0 | 0.0009 |
| fireworks/spot | unknown | no | 78.0 | 59 | 0 | 1.00 | 70.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 488.0 | 0.0027 |
| river | unknown | yes | 78.0 | 59 | 0 | 1.00 | 65.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 520.5 | 0.0020 |
| stepfun/fp8 | fp8 | no | 78.0 | 59 | 0 | 1.00 | 75.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 672.0 | 0.0013 |
| ionstream | unknown | yes | 76.3 | 59 | 0.00 | 1.00 | 70.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 375.5 | 0.0032 |
| near-ai | unknown | no | 76.3 | 59 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1851.0 | 0.0050 |
| nebius/fp4 | fp4 | yes | 76.3 | 59 | 0.00 | 1.00 | 80.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 462.0 | 0.0055 |
| venice/fp8 | fp8 | no | 76.3 | 59 | 0.00 | 1.00 | 75.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 797.5 | 0.0033 |
| baidu/fp8 | fp8 | no | 74.6 | 59 | 0 | 1.00 | 85.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 637.5 | 0.0015 |
| pearl-research/fp4 | fp4 | yes | 72.9 | 59 | 0.00 | 1.00 | 65.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 727.5 | 0.0010 |
| streamlake/fp8 | fp8 | no | 72.9 | 59 | 0.00 | 1.00 | 65.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1480.0 | 0.0013 |
| relace/fp4 | fp4 | no | 71.2 | 59 | 0 | 1.00 | 65.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 582.5 | 0.0010 |
| relace/prime | fp4 | no | 71.2 | 59 | 0 | 1.00 | 70.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 648.0 | 0.0010 |
| deepseek | unknown | no | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/prime, sail-research/fp4/us, sail-research/fp4, wafer/us, particle-ai/us/flex, ambient/fp4, cohere/fp8, pearl-research/fp4, particle-ai/us, tenstorrent/fp8, morph/fp8, wafer/mxfp4, fireworks/spot/flex, pareto-inference/fp8, stepfun/fp8, streamlake/fp8, cloudflare, deepinfra/fp8/flex, baidu/fp8, relace/fp4, inference-net/us, inference-net/fp8, particle-ai/global, deepinfra/fp8, reka, primalabs, river, fireworks/flex, fireworks/spot, siliconflow/fp8, deepseek, makora/fp8, alibaba, doubleword/fp8, venice/fp8, inceptron/fp4, primeintellect, digitalocean, ionstream, crusoe/fp8, fireworks/us/spot, featherless/fp8, modal, google-vertex/global, nebius/fp4, coreweave/fp8, near-ai, mistral/fp8, fireworks, baseten, parasail/fp8, fireworks/us, modal/fast, crusoe/fp8/fast, particle-ai/us/fast, morph/fast, baseten/fast. Prompts with no plurality (excluded from exact match): 1.

## mistral-large-4-0 (`mistralai/mistral-large-4-0`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mistral/zdr | unknown | yes | 100.0 | 60 | n/a | 1.00 | 100.0 | 40.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 9 | 2340.0 | 0.0400 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: mistral/zdr. Prompts with no plurality (excluded from exact match): 0.

## glm-5.3-flash (`z-ai/glm-5.3-flash`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sail-research/us | fp4 | yes | 100.0 | 60 | n/a | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3182.5 | 0.0033 |
| darkbloom/fp4 | fp4 | yes | 98.3 | 60 | 0 | 1.00 | 95.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1905.5 | 0.0011 |
| particle-ai/global | nvfp4 | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 638.0 | 0.0019 |
| particle-ai/nvfp4/fast | nvfp4 | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 359.0 | 0.0072 |
| reka | unknown | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 403.5 | 0.0040 |
| relace/fp4 | fp4 | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1132.5 | 0.0006 |
| sail-research/fp4 | fp4 | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3096.5 | 0.0033 |
| baseten/fp8 | fp8 | no | 96.7 | 60 | 0.00 | 1.00 | 95.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 484.0 | 0.0036 |
| coreweave/nvfp4 | nvfp4 | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 650.0 | 0.0021 |
| crusoe/fp4 | fp4 | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 817.0 | 0.0022 |
| deepinfra/fp4 | fp4 | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 792.0 | 0.0029 |
| fireworks/flex | unknown | no | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 764.5 | 0.0007 |
| fireworks/spot/flex | unknown | no | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 796.0 | 0.0007 |
| friendli/zdr | unknown | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 336.5 | 0.0028 |
| inceptron/fp8 | fp8 | yes | 96.7 | 60 | 0.00 | 1.00 | 95.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 619.0 | 0.0024 |
| near-ai/fp8 | fp8 | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1306.0 | 0.0019 |
| nebius/fp4 | fp4 | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 890.5 | 0.0028 |
| parasail/fp8 | fp8 | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 470.0 | 0.0027 |
| pareto-inference/nvfp4 | nvfp4 | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1661.5 | 0.0012 |
| particle-ai/nvfp4 | nvfp4 | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 306.0 | 0.0024 |
| river | unknown | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 904.0 | 0.0022 |
| z-ai/fp8 | fp8 | no | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1479.5 | 0.0029 |
| fireworks | unknown | no | 95.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 527.5 | 0.0009 |
| fireworks/spot | unknown | no | 95.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 525.5 | 0.0015 |
| mistral/fp8 | fp8 | yes | 95.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 607.0 | 0.0028 |
| modelrun/fp4 | fp4 | no | 95.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 488.0 | 0.0025 |
| parasail/fast | fp4 | yes | 95.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 754.0 | 0.0037 |
| baidu/fp8 | fp8 | no | 93.3 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2901.0 | 0.0028 |
| doubleword/fp4 | fp4 | yes | 93.3 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 557.5 | 0.0027 |
| fireworks/us | unknown | no | 93.3 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 441.5 | 0.0013 |
| inference-net/fp4 | fp4 | yes | 93.3 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 517.0 | 0.0015 |
| inference-net/us | fp4 | yes | 93.3 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 597.5 | 0.0019 |
| modal/fp4 | fp4 | no | 93.3 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 460.5 | 0.0028 |
| venice | unknown | no | 93.3 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 687.5 | 0.0033 |
| siliconflow/fp8 | fp8 | no | 93.2 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 1.70 | 0 | 0 | 1529.0 | 0.0019 |
| cohere/nvfp4 | nvfp4 | yes | 91.7 | 60 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 538.5 | 0.0015 |
| fireworks/us/spot | unknown | no | 91.7 | 60 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 433.0 | 0.0021 |
| makora/fp4 | fp4 | yes | 91.7 | 60 | 0 | 1.00 | 100.0 | 90.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 407.5 | 0.0022 |
| digitalocean | unknown | no | 90.0 | 60 | 0.00 | 1.00 | 95.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 508.5 | 0.0022 |
| kt | unknown | no | 88.3 | 60 | 0 | 1.00 | 85.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 625.5 | 0.0022 |
| wafer/nvfp4 | nvfp4 | yes | 88.3 | 60 | 0 | 1.00 | 100.0 | 90.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 371.0 | 0.0014 |
| wafer/us | nvfp4 | yes | 88.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 387.5 | 0.0010 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, fireworks/spot/flex, wafer/us, pareto-inference/nvfp4, darkbloom/fp4, wafer/nvfp4, cohere/nvfp4, fireworks/spot, fireworks/flex, near-ai/fp8, particle-ai/global, siliconflow/fp8, particle-ai/nvfp4, fireworks/us/spot, digitalocean, inference-net/us, inference-net/fp4, kt, coreweave/nvfp4, river, crusoe/fp4, inceptron/fp8, makora/fp4, modelrun/fp4, baidu/fp8, doubleword/fp4, mistral/fp8, nebius/fp4, modal/fp4, fireworks, friendli/zdr, parasail/fp8, venice, deepinfra/fp4, z-ai/fp8, sail-research/us, sail-research/fp4, parasail/fast, baseten/fp8, fireworks/us, reka, particle-ai/nvfp4/fast. Prompts with no plurality (excluded from exact match): 0.

## gemma-4-31b-it (`google/gemma-4-31b-it`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| crusoe | unknown | yes | 94.8 | 58 | 0 | 1.00 | 45.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 276.5 | 0.0023 |
| open-inference/bf16 | bf16 | yes | 94.8 | 58 | 0 | 1.00 | 45.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 593.0 | 0.0018 |
| amazon-bedrock/us-east-2 | unknown | no | 93.1 | 58 | 0.00 | 1.00 | 55.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 337.5 | 0.0025 |
| deepinfra/fp8 | fp8 | yes | 93.1 | 58 | 0.00 | 1.00 | 45.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 609.5 | 0.0030 |
| deepinfra/fp8/priority | fp8 | yes | 93.1 | 58 | 0.00 | 1.00 | 45.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 519.5 | 0.0045 |
| sambanova | unknown | no | 92.5 | 53 | 0.00 | 1.00 | 50.0 | 100.0 | 40.0 | 100.0 | 100.0 | 8.30 | 0 | 0 | 50211.0 | 0.0059 |
| deepinfra/fp8/flex | fp8 | yes | 91.4 | 58 | 0 | 1.00 | 45.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1410.0 | 0.0024 |
| friendli/zdr | unknown | yes | 89.7 | 58 | 0.00 | 1.00 | 45.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 262.5 | 0.0023 |
| makora/fp8 | fp8 | yes | 89.7 | 58 | 0.00 | 1.00 | 45.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 279.0 | 0.0020 |
| parasail/fp8 | fp8 | yes | 89.3 | 56 | 0.00 | 1.00 | 42.1 | 100.0 | 33.3 | 100.0 | 100.0 | 3.30 | 0 | 0 | 1154.5 | 0.0024 |
| primeintellect/fp8 | fp8 | yes | 87.9 | 58 | 0 | 1.00 | 50.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 462.0 | 0.0029 |
| siliconflow/fp8 | fp8 | no | 87.9 | 58 | 0 | 1.00 | 45.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 704.0 | 0.0103 |
| coreweave/fp4 | fp4 | yes | 77.6 | 58 | 0 | 1.00 | 40.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 316.0 | 0.0018 |
| deepinfra/turbo | fp4 | yes | 77.6 | 58 | 0 | 1.00 | 50.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 437.0 | 0.0024 |
| modal | unknown | no | 75.0 | 56 | 0.00 | 1.00 | 36.8 | 80.0 | 30.0 | 100.0 | 88.9 | 3.30 | 0 | 4 | 307.0 | 0.0042 |
| kt | unknown | no | 74.1 | 58 | 0 | 1.00 | 35.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 736.5 | 0.0018 |
| chutes/fp4 | fp4 | yes | 70.7 | 58 | 0 | 1.00 | 30.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2604.0 | 0.0016 |
| nextbit/fp4 | fp4 | yes | 70.7 | 58 | 0 | 1.00 | 35.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 380.0 | 0.0020 |
| inferact-vllm/nvfp4 | nvfp4 | yes | 69.0 | 58 | 0.00 | 1.00 | 35.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 360.0 | 0.0020 |
| akashml/fp4 | fp4 | yes | 65.5 | 58 | 0.00 | 1.00 | 30.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 442.0 | 0.0029 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: chutes/fp4, open-inference/bf16, kt, coreweave/fp4, inferact-vllm/nvfp4, makora/fp8, nextbit/fp4, deepinfra/turbo, amazon-bedrock/us-east-2, crusoe, friendli/zdr, parasail/fp8, deepinfra/fp8/flex, akashml/fp4, primeintellect/fp8, deepinfra/fp8, deepinfra/fp8/priority, modal, sambanova, siliconflow/fp8. Prompts with no plurality (excluded from exact match): 2.

## mimo-v2.6-pro (`xiaomi/mimo-v2.6-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8 | fp8 | yes | 98.3 | 59 | 8 | 1.00 | 70.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 647.5 | 0.0058 |
| xiaomi/fp8 | fp8 | no | 91.5 | 59 | 0 | 1.00 | 65.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1367.0 | 0.0066 |
| primalabs/fp8 | fp8 | yes | 89.8 | 59 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 431.0 | 0.0392 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: deepinfra/fp8, xiaomi/fp8, primalabs/fp8. Prompts with no plurality (excluded from exact match): 1.

## Footer

- Rows: 9060; errors 86; misrouted 0; truncated (finish_reason length) 23; skipped by runtime budget stop 0.
- Prompts kept 60 of 60; dropped for budget: 0 ().
- Estimate before sending: $1.5506; billed: $0.666; cap $2.0; runtime budget stop: True.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
