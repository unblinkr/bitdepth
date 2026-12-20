# Bitdepth scorecard 2026-12-20

Run `2026-12-20-live`, source `live`, started 2026-12-20T13:28:03Z, finished 2026-12-20T13:49:46Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseten/fp4 | fp4 | no | 100.0 | 59 | n/a | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 336.0 | 0.0048 |
| baseten/fp4/us | fp4 | no | 98.3 | 59 | 0 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 347.0 | 0.0048 |
| crusoe/bf16 | bf16 | yes | 98.3 | 59 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 351.5 | 0.0018 |
| amazon-bedrock/eu-west-1 | unknown | no | 96.6 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 650.5 | 0.0055 |
| cerebras/fp16 | fp16 | yes | 96.6 | 59 | 0.50 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 2 | 145.0 | 0.0092 |
| digitalocean | unknown | no | 96.6 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1567.5 | 0.0025 |
| groq | unknown | yes | 96.6 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 243.5 | 0.0080 |
| nebius/fp4 | fp4 | yes | 96.6 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 372.0 | 0.0048 |
| parasail/fp4 | fp4 | yes | 96.6 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 526.5 | 0.0047 |
| deepinfra/bf16 | bf16 | yes | 94.9 | 59 | 0 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 2 | 1359.0 | 0.0014 |
| parasail/fast | fp4 | yes | 94.9 | 59 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 2 | 458.5 | 0.0057 |
| primeintellect/fp4 | fp4 | yes | 94.9 | 59 | 0 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 381.0 | 0.0024 |
| sambanova | unknown | no | 94.9 | 59 | 0 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1908.5 | 0.0064 |
| near-ai/fp4 | fp4 | yes | 93.2 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 625.5 | 0.0011 |
| amazon-bedrock | unknown | no | 91.5 | 59 | 0 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 251.5 | 0.0049 |
| coreweave/fp4 | fp4 | yes | 91.5 | 59 | 0 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 558.5 | 0.0013 |
| google-vertex/global | unknown | yes | 81.4 | 59 | 0 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 396.5 | 0.0029 |
| siliconflow/fp8 | fp8 | no | 57.6 | 59 | 0 | 1.00 | 65.0 | 10.0 | 30.0 | 100.0 | 90.0 | 0.00 | 0 | 0 | 1219.5 | 0.0061 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 1.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8 | fp8 | yes | 88.2 | 51 | 3.50 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 723.0 | 0.0210 |
| deepinfra/fp8/flex | fp8 | yes | 86.3 | 51 | 6 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 90.0 | 0.00 | 0 | 0 | 1273.0 | 0.0149 |
| deepinfra/fp8/priority | fp8 | yes | 82.4 | 51 | 10 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 90.0 | 0.00 | 0 | 0 | 659.0 | 0.0251 |
| streamlake/fp8 | fp8 | no | 78.4 | 51 | 7 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2210.5 | 0.0089 |
| alibaba/fp8 | fp8 | yes | 76.5 | 51 | 5.00 | 1.00 | 100.0 | 100.0 | 40.0 | 100.0 | 90.0 | 0.00 | 0 | 0 | 1947.0 | 0.0247 |
| relace/fp4 | fp4 | no | 72.5 | 51 | 4.00 | 1.00 | 100.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 820.5 | 0.0147 |
| azure/us | unknown | no | 56.9 | 51 | 1.00 | 1.00 | 100.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1067.0 | 0.0333 |
| alibaba/fp8/us-east-1 | fp8 | yes | 47.1 | 51 | 0 | 1.00 | 100.0 | 100.0 | 20.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1418.5 | 0.0270 |
| siliconflow/fp8 | fp8 | no | 47.1 | 51 | 1 | 1.00 | 100.0 | 100.0 | 20.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1576.0 | 0.0153 |
| baidu/fp8 | fp8 | no | 45.1 | 51 | 0.50 | 1.00 | 100.0 | 100.0 | 20.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1959.5 | 0.0294 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, streamlake/fp8, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/fp8/us-east-1, baidu/fp8, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 9.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| modal | unknown | no | 96.6 | 58 | 1.00 | 1.00 | 65.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 586.5 | 0.0043 |
| primeintellect | unknown | no | 94.8 | 58 | 13 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 354.5 | 0.0027 |
| cloudflare | unknown | yes | 93.1 | 58 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 800.5 | 0.0012 |
| cohere/fp8 | fp8 | yes | 91.4 | 58 | 0 | 1.00 | 65.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 470.5 | 0.0005 |
| fireworks | unknown | no | 91.4 | 58 | 0 | 1.00 | 70.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 629.5 | 0.0017 |
| fireworks/flex | unknown | no | 91.4 | 58 | 0 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 390.5 | 0.0009 |
| fireworks/spot/flex | unknown | no | 91.4 | 58 | 0 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 389.5 | 0.0013 |
| parasail/fp8 | fp8 | yes | 91.4 | 58 | 0 | 1.00 | 60.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 357.5 | 0.0052 |
| modal/fast | unknown | no | 89.7 | 58 | 0.00 | 1.00 | 60.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 349.5 | 0.0086 |
| ambient/fp4 | fp4 | yes | 87.9 | 58 | 0 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 556.0 | 0.0010 |
| confidential-ai/fp8 | fp8 | yes | 87.9 | 58 | 0 | 1.00 | 70.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 944.5 | 0.0054 |
| fireworks/spot | unknown | no | 87.9 | 58 | 0 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 657.0 | 0.0027 |
| fireworks/ultrafast | unknown | no | 87.9 | 58 | 0 | 1.00 | 80.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 392.0 | 0.0231 |
| makora/fp8 | fp8 | yes | 87.9 | 58 | 0 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 451.0 | 0.0030 |
| particle-ai/fp8/fast | fp8 | yes | 87.9 | 58 | 0 | 1.00 | 65.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 296.0 | 0.0104 |
| reka | unknown | no | 87.9 | 58 | 0 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 417.5 | 0.0019 |
| crusoe/fp8/fast | fp8 | yes | 86.2 | 58 | 0.00 | 1.00 | 65.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 515.5 | 0.0053 |
| digitalocean | unknown | no | 86.2 | 58 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 400.0 | 0.0035 |
| doubleword/fp8 | fp8 | yes | 86.2 | 58 | 0.00 | 1.00 | 60.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 472.0 | 0.0019 |
| hyperbolic/fp8 | fp8 | no | 86.2 | 58 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 852.5 | 0.0013 |
| inference-net/fp8 | fp8 | yes | 86.2 | 58 | 0.00 | 1.00 | 65.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 399.0 | 0.0014 |
| inference-net/us | fp8 | yes | 86.2 | 58 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 367.5 | 0.0016 |
| anyscale | unknown | yes | 84.5 | 58 | 0 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 631.5 | 0.0026 |
| baseten | unknown | no | 84.5 | 58 | 0 | 1.00 | 65.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 321.5 | 0.0072 |
| baseten/us | unknown | no | 84.5 | 58 | 0 | 1.00 | 65.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 339.0 | 0.0072 |
| river | unknown | yes | 84.5 | 58 | 0 | 1.00 | 65.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 679.0 | 0.0021 |
| sail-research/fp4/us | fp4 | yes | 84.5 | 58 | 0 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 540.5 | 0.0015 |
| venice/fp8 | fp8 | no | 84.5 | 58 | 0 | 1.00 | 70.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 447.0 | 0.0025 |
| alibaba | unknown | yes | 82.8 | 58 | 0.00 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 804.5 | 0.0033 |
| crusoe/fp8 | fp8 | yes | 82.8 | 58 | 0.00 | 1.00 | 65.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 461.5 | 0.0037 |
| deepinfra/fp8 | fp8 | yes | 82.8 | 58 | 0.00 | 1.00 | 55.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 374.0 | 0.0015 |
| deepinfra/fp8/flex | fp8 | yes | 82.8 | 58 | 0.00 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 864.5 | 0.0013 |
| inceptron/fp4 | fp4 | yes | 82.8 | 58 | 0.00 | 1.00 | 65.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 476.5 | 0.0030 |
| particle-ai/fp8 | fp8 | yes | 82.8 | 58 | 0.00 | 1.00 | 70.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 402.0 | 0.0019 |
| tenstorrent/fp8 | fp8 | yes | 82.8 | 58 | 0.00 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 869.0 | 0.0010 |
| wafer/us | mxfp4 | yes | 82.8 | 58 | 0.00 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 378.0 | 0.0013 |
| coreweave/fp8 | fp8 | yes | 81.0 | 58 | 0 | 1.00 | 60.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 380.5 | 0.0039 |
| inworld | unknown | yes | 81.0 | 58 | 0 | 1.00 | 70.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 520.5 | 0.0050 |
| sail-research/fp4 | fp4 | yes | 81.0 | 58 | 0 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 537.5 | 0.0014 |
| wafer/mxfp4 | mxfp4 | yes | 81.0 | 58 | 0 | 1.00 | 65.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 337.0 | 0.0011 |
| baseten/fast | unknown | no | 79.3 | 58 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 297.5 | 0.0137 |
| fireworks/us | unknown | no | 79.3 | 58 | 0.00 | 1.00 | 55.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 411.5 | 0.0027 |
| fireworks/us/spot | unknown | no | 79.3 | 58 | 0.00 | 1.00 | 55.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 407.0 | 0.0041 |
| google-vertex/global | unknown | yes | 79.3 | 58 | 0.00 | 1.00 | 80.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 497.5 | 0.0055 |
| mistral/fp8 | fp8 | yes | 79.3 | 58 | 0.00 | 1.00 | 65.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 546.5 | 0.0058 |
| baidu/fp8 | fp8 | no | 77.6 | 58 | 0 | 1.00 | 80.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1089.5 | 0.0050 |
| near-ai | unknown | no | 74.1 | 58 | 0 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1919.5 | 0.0054 |
| nebius/fp4 | fp4 | yes | 74.1 | 58 | 0 | 1.00 | 80.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 383.5 | 0.0056 |
| streamlake/fp8 | fp8 | no | 74.1 | 58 | 0 | 1.00 | 65.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1953.5 | 0.0014 |
| pearl-research/fp4 | fp4 | yes | 72.4 | 58 | 0.00 | 1.00 | 55.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 716.5 | 0.0011 |
| relace | unknown | no | 72.4 | 58 | 0.00 | 1.00 | 60.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 784.0 | 0.0010 |
| relace/prime | unknown | no | 72.4 | 58 | 0.00 | 1.00 | 65.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 714.5 | 0.0010 |
| siliconflow/fp8 | fp8 | no | 67.2 | 58 | 0 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 729.5 | 0.0025 |
| stepfun/fp8 | fp8 | no | 67.2 | 58 | 0 | 1.00 | 65.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 586.0 | 0.0013 |
| modelrun/fp4 | fp4 | no | 58.6 | 58 | 0.00 | 1.00 | 80.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 569.5 | 0.0011 |
| mistral/contributor | fp8 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/prime, wafer/us, ambient/fp4, cohere/fp8, pearl-research/fp4, particle-ai/fp8, tenstorrent/fp8, modelrun/fp4, wafer/mxfp4, hyperbolic/fp8, inference-net/us, inference-net/fp8, fireworks/spot/flex, stepfun/fp8, streamlake/fp8, cloudflare, deepinfra/fp8/flex, sail-research/fp4/us, sail-research/fp4, deepinfra/fp8, relace, reka, doubleword/fp8, river, venice/fp8, primeintellect, anyscale, fireworks/flex, fireworks/spot, siliconflow/fp8, inceptron/fp4, makora/fp8, alibaba, digitalocean, crusoe/fp8, fireworks/us/spot, mistral/contributor, modal, baidu/fp8, coreweave/fp8, inworld, confidential-ai/fp8, google-vertex/global, nebius/fp4, near-ai, mistral/fp8, fireworks, parasail/fp8, baseten/us, baseten, fireworks/us, modal/fast, crusoe/fp8/fast, particle-ai/fp8/fast, baseten/fast, fireworks/ultrafast. Prompts with no plurality (excluded from exact match): 2.

## mistral-large-4-0 (`mistralai/mistral-large-4-0`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mistral/zdr | unknown | yes | 100.0 | 59 | n/a | 1.00 | 100.0 | 50.0 | 50.0 | 100.0 | 80.0 | 0.00 | 0 | 11 | 2478.0 | 0.0406 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: mistral/zdr. Prompts with no plurality (excluded from exact match): 0.

## glm-5.3-flash (`z-ai/glm-5.3-flash`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| coreweave/nvfp4 | nvfp4 | yes | 100.0 | 60 | n/a | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 536.5 | 0.0022 |
| hyperbolic/zdr/bf16 | bf16 | no | 100.0 | 60 | n/a | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1065.5 | 0.0012 |
| inworld | unknown | no | 100.0 | 60 | n/a | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 434.5 | 0.0028 |
| pareto-inference/nvfp4 | nvfp4 | yes | 100.0 | 60 | n/a | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1790.0 | 0.0012 |
| particle-ai/nvfp4/fast | nvfp4 | yes | 100.0 | 60 | n/a | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 269.0 | 0.0074 |
| siliconflow/fp8 | fp8 | no | 100.0 | 60 | n/a | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1773.0 | 0.0020 |
| baidu/fp8 | fp8 | no | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 3100.5 | 0.0028 |
| baseten/fp8 | fp8 | no | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 476.0 | 0.0022 |
| cohere/nvfp4 | nvfp4 | yes | 98.3 | 60 | 0 | 1.00 | 95.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 431.5 | 0.0015 |
| crusoe/fp4 | fp4 | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 730.5 | 0.0022 |
| dekallm | unknown | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 728.5 | 0.0022 |
| fireworks/spot/flex | unknown | no | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1799.0 | 0.0007 |
| inceptron/fp8 | fp8 | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 680.5 | 0.0029 |
| modelrun/fp4 | fp4 | no | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 546.0 | 0.0028 |
| near-ai/fp8 | fp8 | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 649.5 | 0.0020 |
| parasail/fast | fp4 | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 471.5 | 0.0035 |
| parasail/fp8 | fp8 | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 667.5 | 0.0028 |
| reka | unknown | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 363.5 | 0.0041 |
| river | unknown | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 795.5 | 0.0023 |
| sail-research/fp4 | fp4 | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 753.0 | 0.0031 |
| sail-research/us | fp4 | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 762.0 | 0.0034 |
| deepinfra/fp4 | fp4 | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 582.5 | 0.0028 |
| fireworks/flex | unknown | no | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1443.5 | 0.0009 |
| mistral/fp8 | fp8 | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 613.0 | 0.0028 |
| nebius/fp4 | fp4 | yes | 96.7 | 60 | 0.00 | 1.00 | 95.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 799.0 | 0.0028 |
| particle-ai/nvfp4/us | nvfp4 | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 355.0 | 0.0025 |
| pearl-research/fp4 | fp4 | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 549.0 | 0.0013 |
| wafer/nvfp4 | nvfp4 | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 724.0 | 0.0014 |
| doubleword/fp4 | fp4 | yes | 95.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 527.5 | 0.0019 |
| fireworks/spot | unknown | no | 95.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 948.5 | 0.0014 |
| fireworks/us | unknown | no | 95.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 656.5 | 0.0015 |
| fireworks/us/spot | unknown | no | 95.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 653.0 | 0.0022 |
| friendli | unknown | yes | 95.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 358.5 | 0.0031 |
| modal/fp4 | fp4 | no | 95.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 497.0 | 0.0028 |
| wafer/us | nvfp4 | yes | 95.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 961.5 | 0.0011 |
| digitalocean | unknown | no | 93.3 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 480.0 | 0.0019 |
| kt | unknown | no | 93.3 | 60 | 0.00 | 1.00 | 90.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 783.0 | 0.0014 |
| fireworks | unknown | no | 91.7 | 60 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 931.0 | 0.0009 |
| inference-net/fp4 | fp4 | yes | 91.7 | 60 | 0 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 444.5 | 0.0016 |
| z-ai/fp8 | fp8 | no | 91.7 | 60 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1497.0 | 0.0028 |
| inference-net/us | fp4 | yes | 90.0 | 60 | 0.00 | 1.00 | 95.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 488.5 | 0.0023 |
| makora/fp4 | fp4 | yes | 90.0 | 60 | 0.00 | 1.00 | 100.0 | 80.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 354.0 | 0.0023 |
| ionstream/nvfp4 | nvfp4 | yes | 81.7 | 60 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 456.0 | 0.0030 |
| mistral/contributor | fp8 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: fireworks/spot/flex, wafer/us, pareto-inference/nvfp4, hyperbolic/zdr/bf16, wafer/nvfp4, pearl-research/fp4, cohere/nvfp4, fireworks/spot, fireworks/flex, kt, near-ai/fp8, digitalocean, doubleword/fp4, siliconflow/fp8, dekallm, particle-ai/nvfp4/us, fireworks/us/spot, baseten/fp8, coreweave/nvfp4, mistral/contributor, river, crusoe/fp4, inference-net/us, inference-net/fp4, makora/fp4, inworld, modelrun/fp4, baidu/fp8, mistral/fp8, nebius/fp4, modal/fp4, fireworks, friendli, parasail/fp8, deepinfra/fp4, z-ai/fp8, inceptron/fp8, sail-research/us, sail-research/fp4, parasail/fast, ionstream/nvfp4, fireworks/us, reka, particle-ai/nvfp4/fast. Prompts with no plurality (excluded from exact match): 0.

## gemma-4-31b-it (`google/gemma-4-31b-it`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| crusoe | unknown | yes | 91.7 | 60 | 0 | 1.00 | 35.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 425.0 | 0.0024 |
| deepinfra/fp8/flex | fp8 | yes | 88.3 | 60 | 0 | 1.00 | 35.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1237.5 | 0.0024 |
| amazon-bedrock/us-east-2 | unknown | no | 86.7 | 60 | 0.00 | 1.00 | 45.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 320.5 | 0.0025 |
| deepinfra/fp8 | fp8 | yes | 86.7 | 60 | 0.00 | 1.00 | 35.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 590.5 | 0.0030 |
| makora/fp8 | fp8 | yes | 86.7 | 60 | 0.00 | 1.00 | 40.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 261.5 | 0.0020 |
| open-inference/bf16 | bf16 | yes | 86.7 | 60 | 0.00 | 1.00 | 35.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 241.5 | 0.0018 |
| primeintellect/fp8 | fp8 | yes | 86.7 | 60 | 0.00 | 1.00 | 35.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 402.5 | 0.0029 |
| deepinfra/fp8/priority | fp8 | yes | 85.0 | 60 | 0 | 1.00 | 35.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 462.5 | 0.0046 |
| parasail/fp8 | fp8 | yes | 85.0 | 60 | 0 | 1.00 | 40.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 563.0 | 0.0025 |
| siliconflow/fp8 | fp8 | no | 85.0 | 60 | 0 | 1.00 | 35.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 700.5 | 0.0104 |
| friendli | unknown | yes | 83.3 | 60 | 0.00 | 1.00 | 30.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 263.0 | 0.0024 |
| featherless/fp8 | fp8 | yes | 81.7 | 60 | 0 | 1.00 | 40.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1865.0 | 0.0018 |
| sambanova | unknown | no | 81.7 | 60 | 0 | 1.00 | 30.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1350.0 | 0.0064 |
| coreweave/fp4 | fp4 | yes | 78.3 | 60 | 0 | 1.00 | 30.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 276.5 | 0.0018 |
| kt | unknown | no | 75.0 | 60 | 0 | 1.00 | 30.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 454.5 | 0.0018 |
| deepinfra/turbo | fp4 | yes | 70.0 | 60 | 0.00 | 1.00 | 35.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 421.5 | 0.0024 |
| inworld | unknown | no | 70.0 | 60 | 0.00 | 1.00 | 25.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 211.0 | 0.0021 |
| modelrun/fp4 | fp4 | no | 70.0 | 60 | 0.00 | 1.00 | 30.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 385.0 | 0.0021 |
| chutes/fp4 | fp4 | yes | 68.3 | 60 | 0 | 1.00 | 30.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1326.0 | 0.0021 |
| modal | unknown | no | 68.3 | 60 | 0 | 1.00 | 40.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 266.0 | 0.0040 |
| nextbit/fp4 | fp4 | yes | 63.3 | 60 | 0.00 | 1.00 | 25.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 383.0 | 0.0020 |
| akashml/fp4 | fp4 | yes | 58.3 | 60 | 0 | 1.00 | 20.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 439.0 | 0.0029 |
| inferact-vllm/openrouter | nvfp4 | yes | 56.7 | 60 | 0.00 | 1.00 | 25.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 329.5 | 0.0032 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: open-inference/bf16, kt, coreweave/fp4, featherless/fp8, makora/fp8, chutes/fp4, nextbit/fp4, modelrun/fp4, inworld, deepinfra/turbo, amazon-bedrock/us-east-2, crusoe, friendli, parasail/fp8, deepinfra/fp8/flex, primeintellect/fp8, akashml/fp4, deepinfra/fp8, inferact-vllm/openrouter, deepinfra/fp8/priority, modal, sambanova, siliconflow/fp8. Prompts with no plurality (excluded from exact match): 0.

## mimo-v2.6-pro (`xiaomi/mimo-v2.6-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| primalabs/fp8 | fp8 | yes | 98.2 | 55 | 0 | 1.00 | 80.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 748.5 | 0.0241 |
| xiaomi/fp8 | fp8 | no | 96.4 | 55 | 4.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1454.0 | 0.0068 |
| deepinfra/fp8 | fp8 | yes | 92.7 | 55 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 506.5 | 0.0059 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: deepinfra/fp8, xiaomi/fp8, primalabs/fp8. Prompts with no plurality (excluded from exact match): 5.

## Footer

- Rows: 9300; errors 120; misrouted 0; truncated (finish_reason length) 27; skipped by runtime budget stop 1.
- Prompts kept 60 of 60; dropped for budget: 0 ().
- Estimate before sending: $1.6824; billed: $0.7363; cap $2.0; runtime budget stop: True.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
