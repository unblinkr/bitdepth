# Bitdepth scorecard 2026-12-27

Run `2026-12-27-live`, source `live`, started 2026-12-27T14:38:37Z, finished 2026-12-27T15:24:01Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baseten/fp4 | fp4 | no | 100.0 | 59 | n/a | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 338.0 | 0.0047 |
| cerebras/fp16 | fp16 | yes | 100.0 | 59 | n/a | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 230.0 | 0.0092 |
| parasail/fp4 | fp4 | yes | 100.0 | 59 | n/a | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 2 | 477.0 | 0.0051 |
| baseten/fp4/us | fp4 | no | 98.3 | 59 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 346.0 | 0.0047 |
| crusoe/bf16 | bf16 | yes | 98.3 | 59 | 0 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 3 | 392.0 | 0.0020 |
| deepinfra/bf16 | bf16 | yes | 98.3 | 59 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 4022.0 | 0.0014 |
| digitalocean | unknown | no | 98.3 | 59 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1748.5 | 0.0024 |
| groq | unknown | yes | 98.3 | 59 | 0 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 269.5 | 0.0077 |
| sambanova | unknown | no | 98.3 | 59 | 0 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 541.0 | 0.0065 |
| amazon-bedrock | unknown | no | 96.6 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 414.5 | 0.0054 |
| near-ai/fp4 | fp4 | yes | 96.6 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 2 | 910.5 | 0.0012 |
| amazon-bedrock/eu-west-1 | unknown | no | 94.9 | 59 | 0 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 502.5 | 0.0057 |
| coreweave/fp4 | fp4 | yes | 94.9 | 59 | 0 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 2 | 649.5 | 0.0014 |
| primeintellect/fp4 | fp4 | yes | 94.9 | 59 | 0 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 523.0 | 0.0024 |
| parasail/fast | fp4 | yes | 93.2 | 59 | 0.00 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 455.0 | 0.0059 |
| chutes/mxfp4 | mxfp4 | yes | 88.1 | 59 | 0 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 2 | 1603.5 | 0.0067 |
| google-vertex/global | unknown | yes | 81.4 | 59 | 0 | 1.00 | 80.0 | 100.0 | 20.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 458.5 | 0.0029 |
| siliconflow/fp8 | fp8 | no | 66.1 | 59 | 0.00 | 1.00 | 80.0 | 30.0 | 20.0 | 100.0 | 90.0 | 0.00 | 0 | 0 | 1270.5 | 0.0060 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 1.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8 | fp8 | yes | 88.7 | 53 | 1.00 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1306.5 | 0.0189 |
| deepinfra/fp8/priority | fp8 | yes | 88.7 | 53 | 1.00 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 897.0 | 0.0242 |
| relace/fp4 | fp4 | no | 81.1 | 53 | 8.50 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 703.0 | 0.0144 |
| alibaba/fp8 | fp8 | yes | 79.2 | 53 | 8 | 1.00 | 100.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1900.5 | 0.0240 |
| deepinfra/fp8/flex | fp8 | yes | 79.2 | 53 | 1 | 1.00 | 100.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1761.0 | 0.0154 |
| azure/us | unknown | no | 58.5 | 53 | 1.00 | 1.00 | 100.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1210.5 | 0.0330 |
| baidu/fp8 | fp8 | no | 48.6 | 37 | 1 | 1.00 | 100.0 | 100.0 | 37.5 | 100.0 | 100.0 | 30.0 | 0 | 0 | 1630.0 | 0.0187 |
| siliconflow/fp8 | fp8 | no | 47.2 | 53 | 0.50 | 1.00 | 95.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1642.0 | 0.0145 |
| alibaba/us-east-1 | unknown | yes | 45.3 | 53 | 0 | 1.00 | 95.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1450.0 | 0.0260 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/us-east-1, baidu/fp8, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 7.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fireworks/spot/flex | unknown | no | 93.1 | 58 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 353.5 | 0.0013 |
| particle-ai/fp8/fast | fp8 | yes | 93.1 | 58 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 322.0 | 0.0103 |
| anyscale | unknown | yes | 89.7 | 58 | 0.00 | 1.00 | 60.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 550.0 | 0.0024 |
| cloudflare | unknown | yes | 89.7 | 58 | 0.00 | 1.00 | 60.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 788.0 | 0.0012 |
| crusoe/fp8/fast | fp8 | yes | 89.7 | 58 | 0.00 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 520.5 | 0.0073 |
| doubleword/fp8 | fp8 | yes | 89.7 | 58 | 0.00 | 1.00 | 65.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 480.5 | 0.0019 |
| fireworks/spot | unknown | no | 89.7 | 58 | 0.00 | 1.00 | 75.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 384.0 | 0.0009 |
| modal/fast | unknown | no | 89.7 | 58 | 0.00 | 1.00 | 65.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 309.5 | 0.0086 |
| reka | unknown | no | 89.7 | 58 | 0.00 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 340.5 | 0.0019 |
| wafer/mxfp4 | mxfp4 | yes | 89.7 | 58 | 0.00 | 1.00 | 70.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 354.5 | 0.0014 |
| wafer/us | mxfp4 | yes | 89.7 | 58 | 1.50 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 362.5 | 0.0010 |
| crusoe/fp8 | fp8 | yes | 87.9 | 58 | 0 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 529.0 | 0.0037 |
| deepinfra/fp8/flex | fp8 | yes | 87.9 | 58 | 0 | 1.00 | 70.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 942.5 | 0.0012 |
| fireworks/flex | unknown | no | 87.9 | 58 | 0 | 1.00 | 75.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 383.5 | 0.0008 |
| inference-net/fp8 | fp8 | yes | 87.9 | 58 | 0 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 354.5 | 0.0013 |
| particle-ai/fp8 | fp8 | yes | 87.9 | 58 | 0 | 1.00 | 80.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 303.0 | 0.0027 |
| cohere/fp8 | fp8 | yes | 86.2 | 58 | 0.00 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 489.0 | 0.0010 |
| digitalocean | unknown | no | 86.2 | 58 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 466.0 | 0.0035 |
| fireworks | unknown | no | 86.2 | 58 | 0.00 | 1.00 | 75.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 407.5 | 0.0014 |
| fireworks/ultrafast | unknown | no | 86.2 | 58 | 0.00 | 1.00 | 80.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 295.5 | 0.0224 |
| inference-net/us | fp8 | yes | 86.2 | 58 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 332.0 | 0.0017 |
| parasail/fp8 | fp8 | yes | 86.2 | 58 | 0.00 | 1.00 | 70.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 275.0 | 0.0051 |
| primeintellect | unknown | no | 86.2 | 58 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 313.0 | 0.0025 |
| baseten | unknown | no | 84.5 | 58 | 0 | 1.00 | 65.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 330.5 | 0.0100 |
| deepinfra/fp8 | fp8 | yes | 84.5 | 58 | 0 | 1.00 | 55.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 325.0 | 0.0015 |
| inworld/us | unknown | yes | 84.5 | 58 | 0 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 317.0 | 0.0032 |
| modal | unknown | no | 84.5 | 58 | 0 | 1.00 | 80.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 538.0 | 0.0046 |
| primalabs | unknown | yes | 84.5 | 58 | 0 | 1.00 | 70.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 551.0 | 0.0017 |
| ambient/fp4 | fp4 | yes | 82.8 | 58 | 0.00 | 1.00 | 55.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 450.5 | 0.0009 |
| baseten/fast | unknown | no | 82.8 | 58 | 0.00 | 1.00 | 65.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 340.0 | 0.0072 |
| baseten/us | unknown | no | 82.8 | 58 | 0.00 | 1.00 | 60.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 319.0 | 0.0039 |
| fireworks/us | unknown | no | 82.8 | 58 | 0.00 | 1.00 | 65.0 | 100.0 | 20.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 427.5 | 0.0025 |
| inceptron/fp4 | fp4 | yes | 82.8 | 58 | 0.00 | 1.00 | 70.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 417.0 | 0.0041 |
| mistral/fp8 | fp8 | yes | 82.8 | 58 | 0.00 | 1.00 | 60.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 613.5 | 0.0052 |
| sail-research/fp4/us | fp4 | yes | 82.8 | 58 | 0.00 | 1.00 | 65.0 | 100.0 | 20.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 389.0 | 0.0014 |
| fireworks/us/spot | unknown | no | 81.0 | 58 | 0 | 1.00 | 65.0 | 100.0 | 20.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 424.0 | 0.0036 |
| google-vertex/global | unknown | yes | 81.0 | 58 | 0 | 1.00 | 75.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 416.5 | 0.0053 |
| venice/fp8 | fp8 | no | 81.0 | 58 | 0 | 1.00 | 75.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 470.0 | 0.0025 |
| alibaba | unknown | yes | 79.3 | 58 | 0.00 | 1.00 | 75.0 | 100.0 | 20.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 710.5 | 0.0017 |
| coreweave/fp8 | fp8 | yes | 79.3 | 58 | 0.00 | 1.00 | 60.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 293.0 | 0.0039 |
| sail-research/fp4 | fp4 | yes | 79.3 | 58 | 0.00 | 1.00 | 70.0 | 100.0 | 20.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 417.5 | 0.0010 |
| siliconflow/fp8 | fp8 | no | 79.3 | 58 | 0.00 | 1.00 | 70.0 | 100.0 | 20.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1580.5 | 0.0025 |
| baidu/fp8 | fp8 | no | 75.9 | 58 | 0.00 | 1.00 | 75.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 885.0 | 0.0050 |
| hyperbolic/fp8 | fp8 | no | 75.9 | 58 | 0.00 | 1.00 | 80.0 | 100.0 | 20.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 595.5 | 0.0013 |
| makora/fp8 | fp8 | yes | 74.1 | 58 | 0 | 1.00 | 80.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 341.5 | 0.0027 |
| river | unknown | yes | 74.1 | 58 | 0 | 1.00 | 75.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 664.5 | 0.0022 |
| streamlake/fp8 | fp8 | no | 74.1 | 58 | 0 | 1.00 | 70.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2076.0 | 0.0014 |
| stepfun/fp8 | fp8 | no | 72.4 | 58 | 0.00 | 1.00 | 65.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 694.0 | 0.0013 |
| near-ai | unknown | no | 70.7 | 58 | 0 | 1.00 | 65.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1711.0 | 0.0053 |
| relace/fp8 | fp8 | no | 70.7 | 58 | 0 | 1.00 | 70.0 | 100.0 | 20.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 737.0 | 0.0019 |
| pearl-research/fp4 | fp4 | yes | 62.5 | 32 | 0.00 | 1.00 | 66.7 | 100.0 | 16.7 | 100.0 | 100.0 | 45.0 | 0 | 0 | 949.0 | 0.0005 |
| modelrun/fp4 | fp4 | no | 62.1 | 58 | 0.00 | 1.00 | 90.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 674.0 | 0.0011 |
| mistral/contributor | fp8 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: wafer/us, ambient/fp4, cohere/fp8, pearl-research/fp4, particle-ai/fp8, modelrun/fp4, wafer/mxfp4, hyperbolic/fp8, inference-net/us, inference-net/fp8, fireworks/spot/flex, stepfun/fp8, streamlake/fp8, cloudflare, deepinfra/fp8/flex, sail-research/fp4/us, sail-research/fp4, alibaba, deepinfra/fp8, reka, primalabs, doubleword/fp8, river, venice/fp8, relace/fp8, primeintellect, anyscale, fireworks/flex, fireworks/spot, makora/fp8, siliconflow/fp8, inworld/us, digitalocean, crusoe/fp8, fireworks/us/spot, baseten/us, baseten, mistral/contributor, modal, baidu/fp8, inceptron/fp4, coreweave/fp8, google-vertex/global, near-ai, mistral/fp8, fireworks, parasail/fp8, fireworks/us, modal/fast, crusoe/fp8/fast, particle-ai/fp8/fast, baseten/fast, fireworks/ultrafast. Prompts with no plurality (excluded from exact match): 2.

## mistral-large-4-0 (`mistralai/mistral-large-4-0`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mistral/zdr | unknown | yes | 100.0 | 60 | n/a | 1.00 | 95.0 | 20.0 | 80.0 | 100.0 | 80.0 | 0.00 | 0 | 11 | 2598.0 | 0.0390 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: mistral/zdr. Prompts with no plurality (excluded from exact match): 0.

## glm-5.3-flash (`z-ai/glm-5.3-flash`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| near-ai/fp8 | fp8 | yes | 100.0 | 60 | n/a | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1020.5 | 0.0019 |
| pareto-inference/nvfp4 | nvfp4 | yes | 100.0 | 60 | n/a | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1039.5 | 0.0012 |
| sail-research/fp4 | fp4 | yes | 100.0 | 60 | n/a | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 626.0 | 0.0029 |
| sail-research/us | fp4 | yes | 100.0 | 60 | n/a | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 896.5 | 0.0033 |
| coreweave/nvfp4 | nvfp4 | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 487.5 | 0.0022 |
| hyperbolic/zdr/bf16 | bf16 | no | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 751.0 | 0.0022 |
| river | unknown | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1074.5 | 0.0022 |
| wafer/nvfp4 | nvfp4 | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 578.5 | 0.0015 |
| wafer/us | nvfp4 | yes | 98.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 521.0 | 0.0010 |
| baidu/fp8 | fp8 | no | 96.7 | 60 | 0.00 | 1.00 | 95.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2334.0 | 0.0028 |
| baseten/fp8 | fp8 | no | 96.7 | 60 | 0.00 | 1.00 | 95.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 492.5 | 0.0036 |
| cohere/nvfp4 | nvfp4 | yes | 96.7 | 60 | 0.00 | 1.00 | 95.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 554.0 | 0.0015 |
| crusoe/fp4 | fp4 | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 877.5 | 0.0022 |
| dekallm | unknown | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 619.5 | 0.0022 |
| fireworks/spot | unknown | no | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 787.5 | 0.0010 |
| friendli | unknown | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 305.0 | 0.0030 |
| inceptron/fp8 | fp8 | yes | 96.7 | 60 | 0.00 | 1.00 | 95.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 582.0 | 0.0029 |
| inworld/us | unknown | no | 96.7 | 60 | 0.00 | 1.00 | 95.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 465.0 | 0.0024 |
| mistral/fp8 | fp8 | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 748.0 | 0.0028 |
| modelrun/fp4 | fp4 | no | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 530.0 | 0.0028 |
| particle-ai/nvfp4/fast | nvfp4 | yes | 96.7 | 60 | 0.00 | 1.00 | 95.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 320.5 | 0.0074 |
| particle-ai/nvfp4/us | nvfp4 | yes | 96.7 | 60 | 0.00 | 1.00 | 95.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 443.5 | 0.0026 |
| reka | unknown | yes | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 458.0 | 0.0039 |
| siliconflow/fp8 | fp8 | no | 96.7 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1804.0 | 0.0019 |
| streamlake/fp8 | fp8 | no | 96.7 | 60 | 0.00 | 1.00 | 95.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1293.0 | 0.0019 |
| deepinfra/fp4 | fp4 | yes | 95.0 | 60 | 0 | 1.00 | 95.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 607.5 | 0.0028 |
| doubleword/fp4 | fp4 | yes | 95.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 475.5 | 0.0019 |
| fireworks | unknown | no | 95.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 754.0 | 0.0010 |
| fireworks/spot/flex | unknown | no | 95.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 801.5 | 0.0007 |
| parasail/fast | fp4 | yes | 95.0 | 60 | 0 | 1.00 | 95.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 401.0 | 0.0037 |
| parasail/fp8 | fp8 | yes | 95.0 | 60 | 0 | 1.00 | 95.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 474.0 | 0.0028 |
| pearl-research/fp4 | fp4 | yes | 95.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 765.5 | 0.0014 |
| digitalocean | unknown | no | 93.3 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 629.5 | 0.0019 |
| fireworks/flex | unknown | no | 93.3 | 60 | 0.00 | 1.00 | 95.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 848.0 | 0.0008 |
| fireworks/us/spot | unknown | no | 93.3 | 60 | 0.00 | 1.00 | 100.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 515.0 | 0.0022 |
| modal/fp4 | fp4 | no | 93.3 | 60 | 0.00 | 1.00 | 95.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 399.0 | 0.0032 |
| makora/fp4 | fp4 | yes | 92.1 | 38 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 36.7 | 0 | 2 | 2217.5 | 0.0026 |
| fireworks/us | unknown | no | 91.7 | 60 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 519.0 | 0.0016 |
| z-ai/fp8 | fp8 | no | 91.7 | 60 | 0 | 1.00 | 100.0 | 100.0 | 90.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1303.5 | 0.0030 |
| kt/fp8 | fp8 | yes | 89.1 | 55 | 0.00 | 1.00 | 89.5 | 100.0 | 77.8 | 100.0 | 100.0 | 8.30 | 0 | 0 | 669.0 | 0.0013 |
| inference-net/us | fp4 | yes | 88.3 | 60 | 0 | 1.00 | 100.0 | 100.0 | 80.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 554.0 | 0.0025 |
| inference-net/fp4 | fp4 | yes | 85.0 | 60 | 0 | 1.00 | 100.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 1 | 499.0 | 0.0019 |
| mistral/contributor | fp8 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: fireworks/spot/flex, wafer/us, pareto-inference/nvfp4, wafer/nvfp4, pearl-research/fp4, cohere/nvfp4, fireworks/spot, fireworks/flex, kt/fp8, near-ai/fp8, digitalocean, streamlake/fp8, doubleword/fp4, siliconflow/fp8, dekallm, particle-ai/nvfp4/us, fireworks/us/spot, coreweave/nvfp4, mistral/contributor, hyperbolic/zdr/bf16, river, crusoe/fp4, inworld/us, inference-net/us, inference-net/fp4, makora/fp4, modelrun/fp4, baidu/fp8, mistral/fp8, modal/fp4, fireworks, friendli, parasail/fp8, deepinfra/fp4, z-ai/fp8, inceptron/fp8, sail-research/us, sail-research/fp4, parasail/fast, baseten/fp8, fireworks/us, reka, particle-ai/nvfp4/fast. Prompts with no plurality (excluded from exact match): 0.

## gemma-4-31b-it (`google/gemma-4-31b-it`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| amazon-bedrock/us-east-2 | unknown | no | 91.5 | 59 | 0 | 1.00 | 55.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 367.5 | 0.0025 |
| featherless/fp8 | fp8 | yes | 91.5 | 59 | 0 | 1.00 | 45.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1454.5 | 0.0018 |
| deepinfra/fp8 | fp8 | yes | 89.8 | 59 | 0.00 | 1.00 | 45.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 566.5 | 0.0032 |
| deepinfra/fp8/priority | fp8 | yes | 89.8 | 59 | 0.00 | 1.00 | 45.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 469.0 | 0.0045 |
| friendli | unknown | yes | 89.8 | 59 | 0.00 | 1.00 | 45.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 273.0 | 0.0023 |
| siliconflow/fp8 | fp8 | no | 89.3 | 56 | 0.00 | 1.00 | 45.0 | 100.0 | 30.0 | 100.0 | 100.0 | 5.00 | 0 | 0 | 719.0 | 0.0097 |
| coreweave/fp4 | fp4 | yes | 88.1 | 59 | 0 | 1.00 | 40.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 313.5 | 0.0018 |
| deepinfra/fp8/flex | fp8 | yes | 88.1 | 59 | 0 | 1.00 | 45.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1360.0 | 0.0024 |
| open-inference/bf16 | bf16 | yes | 88.1 | 59 | 0 | 1.00 | 45.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 305.5 | 0.0018 |
| parasail/fp8 | fp8 | yes | 88.1 | 59 | 0 | 1.00 | 45.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 505.5 | 0.0024 |
| sambanova | unknown | no | 88.1 | 59 | 0 | 1.00 | 45.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1290.5 | 0.0064 |
| primeintellect/fp8 | fp8 | yes | 86.4 | 59 | 0.00 | 1.00 | 45.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 530.5 | 0.0010 |
| deepinfra/turbo | fp4 | yes | 78.0 | 59 | 0 | 1.00 | 45.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 452.0 | 0.0025 |
| chutes/fp4 | fp4 | yes | 74.6 | 59 | 0 | 1.00 | 45.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1430.0 | 0.0016 |
| modal | unknown | no | 74.6 | 59 | 0 | 1.00 | 50.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 391.0 | 0.0040 |
| modelrun/fp4 | fp4 | no | 74.6 | 59 | 0 | 1.00 | 45.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 370.0 | 0.0021 |
| nextbit/fp4 | fp4 | yes | 72.9 | 59 | 0.00 | 1.00 | 40.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 333.5 | 0.0020 |
| inworld/us | unknown | no | 71.2 | 59 | 0 | 1.00 | 35.0 | 100.0 | 30.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 325.5 | 0.0018 |
| kt/nvfp4 | nvfp4 | yes | 69.5 | 59 | 0.00 | 1.00 | 40.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 592.5 | 0.0018 |
| akashml/fp4 | fp4 | yes | 64.4 | 59 | 0 | 1.00 | 30.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 458.5 | 0.0029 |
| inferact-vllm/openrouter | nvfp4 | yes | 61.0 | 59 | 0 | 1.00 | 35.0 | 100.0 | 40.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 350.5 | 0.0032 |
| crusoe | unknown | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: primeintellect/fp8, chutes/fp4, open-inference/bf16, kt/nvfp4, coreweave/fp4, featherless/fp8, inworld/us, nextbit/fp4, modelrun/fp4, deepinfra/turbo, amazon-bedrock/us-east-2, crusoe, friendli, parasail/fp8, deepinfra/fp8/flex, akashml/fp4, deepinfra/fp8, inferact-vllm/openrouter, deepinfra/fp8/priority, modal, sambanova, siliconflow/fp8. Prompts with no plurality (excluded from exact match): 1.

## mimo-v2.6-pro (`xiaomi/mimo-v2.6-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| deepinfra/fp8 | fp8 | yes | 94.7 | 57 | 0 | 1.00 | 80.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 430.0 | 0.0058 |
| xiaomi/fp8 | fp8 | no | 94.7 | 57 | 0 | 1.00 | 75.0 | 100.0 | 70.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1314.5 | 0.0067 |
| primalabs/fp8 | fp8 | yes | 93.0 | 57 | 0.00 | 1.00 | 75.0 | 100.0 | 50.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 340.0 | 0.0393 |
| inworld/us | unknown | no | 86.0 | 57 | 0.00 | 1.00 | 70.0 | 100.0 | 60.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 541.0 | 0.0057 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: inworld/us, deepinfra/fp8, xiaomi/fp8, primalabs/fp8. Prompts with no plurality (excluded from exact match): 3.

## Footer

- Rows: 9000; errors 255; misrouted 0; truncated (finish_reason length) 34; skipped by runtime budget stop 0.
- Prompts kept 60 of 60; dropped for budget: 0 ().
- Estimate before sending: $1.6114; billed: $0.7017; cap $2.0; runtime budget stop: True.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
