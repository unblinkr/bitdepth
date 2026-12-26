# Bitdepth scorecard 2026-12-26

Run `2026-12-26-live`, source `live`, started 2026-12-26T14:15:24Z, finished 2026-12-26T14:32:36Z.
Each row is one OpenRouter endpoint. Exact match is against the reference output for the same prompt; the reference rule per model is in the footer. Family columns are graded against the generated answer. All numbers are percentages unless the column says otherwise.

## gpt-oss-120b (`openai/gpt-oss-120b`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cerebras/fp16 | fp16 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 171.0 | 0.0025 |
| digitalocean | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 1 | 1348.0 | 0.0008 |
| baseten/fp4 | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 371.0 | 0.0014 |
| coreweave/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 707.0 | 0.0004 |
| crusoe/bf16 | bf16 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 332.0 | 0.0004 |
| groq | unknown | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 259.0 | 0.0023 |
| near-ai/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 661.0 | 0.0003 |
| amazon-bedrock | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 700.0 | 0.0017 |
| amazon-bedrock/eu-west-1 | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 749.0 | 0.0019 |
| baseten/fp4/us | fp4 | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 344.0 | 0.0015 |
| deepinfra/bf16 | bf16 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 2614.0 | 0.0004 |
| parasail/fast | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 1 | 561.0 | 0.0018 |
| primeintellect/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 373.0 | 0.0007 |
| google-vertex/global | unknown | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 493.0 | 0.0008 |
| parasail/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 590.0 | 0.0014 |
| sambanova | unknown | no | 80.0 | 15 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 569.0 | 0.0017 |
| siliconflow/fp8 | fp8 | no | 53.3 | 15 | 0 | 1.00 | 66.7 | 0.00 | 66.7 | 100.0 | 66.7 | 0.00 | 0 | 0 | 1614.0 | 0.0017 |

Reference rule: plurality among endpoints declaring bf16 or fp16. Reference endpoints: deepinfra/bf16, crusoe/bf16, cerebras/fp16. Prompts with no plurality (excluded from exact match): 0.

## deepseek-v4-pro (`deepseek/deepseek-v4-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| relace/fp4 | fp4 | no | 92.3 | 13 | 3 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 689.0 | 0.0038 |
| alibaba/fp8 | fp8 | yes | 84.6 | 13 | 1.50 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1536.0 | 0.0062 |
| azure/us | unknown | no | 84.6 | 13 | 0.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 974.0 | 0.0084 |
| deepinfra/fp8/priority | fp8 | yes | 69.2 | 13 | 0.00 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 766.0 | 0.0059 |
| baidu/fp8 | fp8 | no | 63.6 | 11 | 0.00 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 13.3 | 0 | 0 | 1803.0 | 0.0059 |
| alibaba/us-east-1 | unknown | yes | 61.5 | 13 | 0 | 1.00 | 100.0 | 100.0 | 0.00 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1380.0 | 0.0068 |
| deepinfra/fp8 | fp8 | yes | 61.5 | 13 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1324.0 | 0.0051 |
| deepinfra/fp8/flex | fp8 | yes | 61.5 | 13 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1370.0 | 0.0036 |
| siliconflow/fp8 | fp8 | no | 61.5 | 13 | 0 | 1.00 | 100.0 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1511.0 | 0.0039 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: relace/fp4, siliconflow/fp8, deepinfra/fp8/flex, deepinfra/fp8, alibaba/fp8, alibaba/us-east-1, baidu/fp8, azure/us, deepinfra/fp8/priority. Prompts with no plurality (excluded from exact match): 2.

## deepseek-v4.1-flash-1017 (`deepseek/deepseek-v4.1-flash-1017`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ambient/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 594.0 | 0.0002 |
| fireworks/spot | unknown | no | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 411.0 | 0.0002 |
| mistral/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 511.0 | 0.0013 |
| alibaba | unknown | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 661.0 | 0.0004 |
| cloudflare | unknown | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 740.0 | 0.0002 |
| coreweave/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 384.0 | 0.0008 |
| deepinfra/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 409.0 | 0.0004 |
| digitalocean | unknown | no | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 395.0 | 0.0010 |
| fireworks | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 405.0 | 0.0003 |
| fireworks/flex | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 461.0 | 0.0003 |
| fireworks/spot/flex | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 443.0 | 0.0003 |
| hyperbolic/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 800.0 | 0.0003 |
| inceptron/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 386.0 | 0.0011 |
| river | unknown | yes | 93.3 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 684.0 | 0.0006 |
| wafer/mxfp4 | mxfp4 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 358.0 | 0.0004 |
| baseten | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 329.0 | 0.0010 |
| baseten/fast | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 242.0 | 0.0035 |
| baseten/us | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 416.0 | 0.0009 |
| cohere/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 519.0 | 0.0002 |
| crusoe/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 444.0 | 0.0029 |
| crusoe/fp8/fast | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 405.0 | 0.0021 |
| deepinfra/fp8/flex | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 992.0 | 0.0003 |
| doubleword/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 482.0 | 0.0005 |
| fireworks/ultrafast | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 399.0 | 0.0054 |
| fireworks/us | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 374.0 | 0.0006 |
| fireworks/us/spot | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 301.0 | 0.0007 |
| google-vertex/global | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 449.0 | 0.0013 |
| inference-net/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 457.0 | 0.0003 |
| inference-net/us | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 472.0 | 0.0004 |
| inworld/us | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 344.0 | 0.0008 |
| makora/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 308.0 | 0.0007 |
| modal | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 666.0 | 0.0011 |
| modal/fast | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 334.0 | 0.0022 |
| parasail/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 348.0 | 0.0013 |
| particle-ai/fp8/fast | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 301.0 | 0.0029 |
| primalabs | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 4128.0 | 0.0003 |
| primeintellect | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 299.0 | 0.0007 |
| reka | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 391.0 | 0.0005 |
| relace/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 887.0 | 0.0005 |
| sail-research/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 648.0 | 0.0003 |
| venice/fp8 | fp8 | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 423.0 | 0.0006 |
| wafer/us | mxfp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 411.0 | 0.0003 |
| anyscale | unknown | yes | 80.0 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 738.0 | 0.0006 |
| modelrun/fp4 | fp4 | no | 80.0 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 639.0 | 0.0002 |
| pearl-research/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 789.0 | 0.0003 |
| sail-research/fp4/us | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 547.0 | 0.0004 |
| siliconflow/fp8 | fp8 | no | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1527.0 | 0.0007 |
| stepfun/fp8 | fp8 | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 557.0 | 0.0003 |
| streamlake/fp8 | fp8 | no | 80.0 | 15 | 0 | 1.00 | 33.3 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2386.0 | 0.0004 |
| baidu/fp8 | fp8 | no | 73.3 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1151.0 | 0.0013 |
| near-ai | unknown | no | 73.3 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1662.0 | 0.0014 |
| particle-ai/fp8 | fp8 | yes | 73.3 | 15 | 0.00 | 1.00 | 33.3 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 345.0 | 0.0005 |
| mistral/contributor | fp8 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: wafer/us, ambient/fp4, cohere/fp8, pearl-research/fp4, particle-ai/fp8, modelrun/fp4, wafer/mxfp4, hyperbolic/fp8, inference-net/us, inference-net/fp8, fireworks/spot/flex, stepfun/fp8, streamlake/fp8, cloudflare, deepinfra/fp8/flex, sail-research/fp4/us, sail-research/fp4, alibaba, deepinfra/fp8, reka, primalabs, doubleword/fp8, river, venice/fp8, relace/fp8, primeintellect, anyscale, fireworks/flex, fireworks/spot, makora/fp8, siliconflow/fp8, inworld/us, digitalocean, crusoe/fp8, fireworks/us/spot, baseten/us, baseten, mistral/contributor, modal, baidu/fp8, inceptron/fp4, coreweave/fp8, google-vertex/global, near-ai, mistral/fp8, fireworks, parasail/fp8, fireworks/us, modal/fast, crusoe/fp8/fast, particle-ai/fp8/fast, baseten/fast, fireworks/ultrafast. Prompts with no plurality (excluded from exact match): 0.

## mistral-large-4-0 (`mistralai/mistral-large-4-0`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mistral/zdr | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 66.7 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 2 | 2540.0 | 0.0107 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: mistral/zdr. Prompts with no plurality (excluded from exact match): 0.

## glm-5.3-flash (`z-ai/glm-5.3-flash`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baidu/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2356.0 | 0.0008 |
| baseten/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 345.0 | 0.0006 |
| cohere/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 580.0 | 0.0004 |
| coreweave/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 483.0 | 0.0006 |
| crusoe/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 661.0 | 0.0006 |
| deepinfra/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 618.0 | 0.0007 |
| dekallm | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 688.0 | 0.0006 |
| doubleword/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 417.0 | 0.0005 |
| fireworks/spot | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 878.0 | 0.0002 |
| fireworks/spot/flex | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 814.0 | 0.0002 |
| fireworks/us | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1167.0 | 0.0004 |
| fireworks/us/spot | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1317.0 | 0.0006 |
| hyperbolic/zdr/bf16 | bf16 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 625.0 | 0.0006 |
| inceptron/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 479.0 | 0.0008 |
| inference-net/us | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 423.0 | 0.0007 |
| inworld/us | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 364.0 | 0.0006 |
| kt/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 660.0 | 0.0004 |
| makora/fp4 | fp4 | yes | 100.0 | 5 | n/a | 1.00 | n/a | 100.0 | n/a | 100.0 | 100.0 | 66.7 | 0 | 0 | 2267.0 | 0.0004 |
| mistral/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 580.0 | 0.0008 |
| modal/fp4 | fp4 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 373.0 | 0.0008 |
| near-ai/fp8 | fp8 | yes | 100.0 | 14 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 6.70 | 0 | 0 | 1098.5 | 0.0005 |
| parasail/fast | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 512.0 | 0.0009 |
| parasail/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 477.0 | 0.0008 |
| particle-ai/nvfp4/fast | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 266.0 | 0.0020 |
| particle-ai/nvfp4/us | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 299.0 | 0.0007 |
| pearl-research/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 667.0 | 0.0004 |
| reka | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 302.0 | 0.0011 |
| river | unknown | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 876.0 | 0.0006 |
| sail-research/fp4 | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2633.0 | 0.0009 |
| sail-research/us | fp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 2605.0 | 0.0009 |
| siliconflow/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1784.0 | 0.0006 |
| streamlake/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1425.0 | 0.0007 |
| wafer/nvfp4 | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 475.0 | 0.0004 |
| wafer/us | nvfp4 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 441.0 | 0.0003 |
| z-ai/fp8 | fp8 | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1276.0 | 0.0008 |
| digitalocean | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 437.0 | 0.0005 |
| fireworks/flex | unknown | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 812.0 | 0.0002 |
| friendli | unknown | yes | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 350.0 | 0.0008 |
| inference-net/fp4 | fp4 | yes | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 340.0 | 0.0004 |
| modelrun/fp4 | fp4 | no | 93.3 | 15 | 0 | 1.00 | 100.0 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 478.0 | 0.0008 |
| fireworks | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 797.0 | 0.0002 |
| mistral/contributor | fp8 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |
| pareto-inference/nvfp4 | nvfp4 | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: fireworks/spot/flex, wafer/us, pareto-inference/nvfp4, wafer/nvfp4, pearl-research/fp4, cohere/nvfp4, fireworks/spot, fireworks/flex, kt/fp8, near-ai/fp8, digitalocean, doubleword/fp4, siliconflow/fp8, dekallm, particle-ai/nvfp4/us, fireworks/us/spot, baseten/fp8, coreweave/nvfp4, mistral/contributor, hyperbolic/zdr/bf16, river, crusoe/fp4, inworld/us, streamlake/fp8, inference-net/us, inference-net/fp4, makora/fp4, modelrun/fp4, baidu/fp8, mistral/fp8, modal/fp4, fireworks, friendli, parasail/fp8, deepinfra/fp4, z-ai/fp8, inceptron/fp8, sail-research/us, sail-research/fp4, parasail/fast, fireworks/us, reka, particle-ai/nvfp4/fast. Prompts with no plurality (excluded from exact match): 0.

## gemma-4-31b-it (`google/gemma-4-31b-it`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| featherless/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 661.0 | 0.0005 |
| open-inference/bf16 | bf16 | yes | 100.0 | 15 | n/a | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 422.0 | 0.0005 |
| amazon-bedrock/us-east-2 | unknown | no | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 613.0 | 0.0007 |
| deepinfra/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 985.0 | 0.0010 |
| deepinfra/fp8/flex | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1021.0 | 0.0007 |
| primeintellect/fp8 | fp8 | yes | 93.3 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 405.0 | 0.0003 |
| siliconflow/fp8 | fp8 | no | 92.9 | 14 | 0 | 1.00 | 0.00 | 100.0 | 0.00 | 100.0 | 100.0 | 6.70 | 0 | 0 | 1013.0 | 0.0029 |
| coreweave/fp4 | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 339.0 | 0.0005 |
| deepinfra/fp8/priority | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 492.0 | 0.0013 |
| deepinfra/turbo | fp4 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 474.0 | 0.0008 |
| friendli | unknown | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 287.0 | 0.0007 |
| modelrun/fp4 | fp4 | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 432.0 | 0.0006 |
| parasail/fp8 | fp8 | yes | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 523.0 | 0.0007 |
| sambanova | unknown | no | 86.7 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1182.0 | 0.0018 |
| chutes/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1405.0 | 0.0006 |
| inworld/us | unknown | no | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 393.0 | 0.0005 |
| nextbit/fp4 | fp4 | yes | 80.0 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 816.0 | 0.0006 |
| akashml/fp4 | fp4 | yes | 73.3 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 463.0 | 0.0008 |
| modal | unknown | no | 73.3 | 15 | 0.00 | 1.00 | 0.00 | 100.0 | 66.7 | 100.0 | 100.0 | 0.00 | 0 | 0 | 254.0 | 0.0011 |
| inferact-vllm/openrouter | nvfp4 | yes | 66.7 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 359.0 | 0.0009 |
| kt/nvfp4 | nvfp4 | yes | 66.7 | 15 | 0 | 1.00 | 0.00 | 100.0 | 33.3 | 100.0 | 100.0 | 0.00 | 0 | 0 | 488.0 | 0.0005 |
| crusoe | unknown | yes | n/a | 0 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | 100.0 | 0 | 0 | n/a | 0.0000 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: primeintellect/fp8, open-inference/bf16, kt/nvfp4, coreweave/fp4, featherless/fp8, inworld/us, chutes/fp4, nextbit/fp4, modelrun/fp4, deepinfra/turbo, amazon-bedrock/us-east-2, crusoe, friendli, parasail/fp8, deepinfra/fp8/flex, akashml/fp4, deepinfra/fp8, inferact-vllm/openrouter, deepinfra/fp8/priority, modal, sambanova, siliconflow/fp8. Prompts with no plurality (excluded from exact match): 0.

## mimo-v2.6-pro (`xiaomi/mimo-v2.6-pro`)

| Endpoint | Declared quant | Seed | Exact % | Compared | Div. word | Len ratio | Math | JSON | String | Needle | Echo | Err % | Misrouted | Truncated | Latency ms | Cost USD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| inworld/us | unknown | no | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 831.0 | 0.0017 |
| primalabs/fp8 | fp8 | yes | 100.0 | 15 | n/a | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 318.0 | 0.0118 |
| deepinfra/fp8 | fp8 | yes | 93.3 | 15 | 4 | 1.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 515.0 | 0.0017 |
| xiaomi/fp8 | fp8 | no | 93.3 | 15 | 0 | 1.00 | 66.7 | 100.0 | 100.0 | 100.0 | 100.0 | 0.00 | 0 | 0 | 1146.0 | 0.0019 |

Reference rule: plurality across all endpoints (fewer than two declare bf16 or fp16). Reference endpoints: inworld/us, deepinfra/fp8, xiaomi/fp8, primalabs/fp8. Prompts with no plurality (excluded from exact match): 0.

## Footer

- Rows: 2235; errors 74; misrouted 0; truncated (finish_reason length) 6; skipped by runtime budget stop 0.
- Prompts kept 15 of 15; dropped for budget: 0 ().
- Estimate before sending: $0.4404; billed: $0.1887; cap $2.0; runtime budget stop: False.
- Div. word is the median index of the first differing word, on whitespace-split words, over non-matching outputs only. Len ratio is the median of output words divided by reference words.
- Misrouted means the provider named in the response differs from the pinned provider; those rows are excluded from every metric. Detection is at provider level, not endpoint-variant level.
- A row counts as truncated when the endpoint stopped at max_tokens; its output is still scored as returned.
- Numbers describe outputs against a stated reference and nothing else.
