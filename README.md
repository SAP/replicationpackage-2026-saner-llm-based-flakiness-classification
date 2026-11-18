[![REUSE status](https://api.reuse.software/badge/github.com/SAP/replicationpackage-2026-saner-llm-based-flakiness-classification)](https://api.reuse.software/info/github.com/SAP/replicationpackage-2026-saner-llm-based-flakiness-classification)

# ReplicationPackage-2026-SANER-LLM-Based-Flakiness-Classification

## About this project

This repository contains the source code for the paper:

----

Alexander Berndt, Vekil Bekmyradov, Rainer Gemulla, Marcus Kessel, Thomas Bach, Sebastian Baltes. _Can We Classify Flaky Tests Using Only Test Code? An LLM-Based Empirical Study_,
In IEEE International Conference on Software Analysis, Evolution and Reengineering, SANER 2026, Limassol, Cyprus, March 17-20, IEEE, 2026.

----

Copy to cite:

``` bibtex
@inproceedings{10.1109/SANER67736.2026.00016,
author = {Berndt, Alexander and Bekmyradov, Vekil and Gemulla, Rainer and Kessel, Marcus and Bach, Thomas and Baltes, Sebastian},
title = {Can We Classify Flaky Tests Using Only Test Code? An LLM-Based Empirical Study},
year = {2026},
publisher = {IEEE},
booktitle = {{IEEE} International Conference on Software Analysis, Evolution and Reengineering},
location = {Limassol, Cyprus}
}
```

## Requirements and Setup

### Requirements

A local deployment of a large language model via vLLM. In our study, we deployed  [GPT-OSS-120b](https://huggingface.co/openai/gpt-oss-120b) in a docker container with the following command: 

```bash
docker run -d \
  --gpus '"device=0,1,2,3,4,5,6,7"' \
  -e HUGGING_FACE_HUB_TOKEN=$HUGGING_FACE_HUB_TOKEN \
  -e NCCL_P2P_LEVEL=NVL \
  -e NCCL_IB_DISABLE=1 \
  -p 8000:8000 \
  vllm/vllm-openai:v0.13.0 \
  --model openai/gpt-oss-120b \
  --tensor-parallel-size 8 \
  --dtype bfloat16 \
  --max-model-len 52048
```

### Installation

The dependencies for the source code are managed via [`uv`](https://docs.astral.sh/uv/getting-started/installation/). For setup, install required packages via ``uv sync``.

### Datasets

Before executing the code, it is necessary to download the datasets and place them in the ``src/datasets`` folder.
The datasets can be found here:

- FlakeBench: <https://github.com/UT-SE-Research/FlakyLens/tree/0f8eeda32d17ab106d65e0e167dff16f69bb5995/FlakeBench>
- IDoFT: <https://zenodo.org/records/6994692> v1
- FlakyFix <https://figshare.com/s/47f0fb6207ac3f9e2351>

### Structure of the repository

- ``src/datasets``: FlakeBench and IDoFT datasets
- `src/flakiness_classification/llms`: setup for the experiments for RQ1 and RQ2
  - ``src/prompts_flakebench``: raw prompts for the FlakeBench experiments
  - ``src/results``: results from our LLMs
  - ``src/analyze_*``: analysis pipelines for the result files
  - ``src/execute_experiment*``: scripts for starting the experiments
- `src/flakiness_classification/labeling`: manual examination results for RQ3
  - ``src/reviewer*.csv``: labeling results
  - ``src/labeling_results.ipynb``: analysis pipeline


## Support, Feedback, Contributing

This project is open to feature requests/suggestions, bug reports etc. via [GitHub issues](https://github.com/SAP/replicationpackage-2026-saner-llm-based-flakiness-classification/issues). Contribution and feedback are encouraged and always welcome. For more information about how to contribute, the project structure, as well as additional contribution information, see our [Contribution Guidelines](CONTRIBUTING.md).

## Security / Disclosure
If you find any bug that may be a security problem, please follow our instructions at [in our security policy](https://github.com/SAP/replicationpackage-2026-saner-llm-based-flakiness-classification/security/policy) on how to report it. Please do not create GitHub issues for security-related doubts or problems.

## Code of Conduct

We as members, contributors, and leaders pledge to make participation in our community a harassment-free experience for everyone. By participating in this project, you agree to abide by its [Code of Conduct](https://github.com/SAP/.github/blob/main/CODE_OF_CONDUCT.md) at all times.

## Licensing

Copyright 2026 SAP SE or an SAP affiliate company and replicationpackage-2026-saner-llm-based-flakiness-classification contributors. Please see our [LICENSE](LICENSE) for copyright and license information. Detailed information including third-party components and their licensing/copyright information is available [via the REUSE tool](https://api.reuse.software/info/github.com/SAP/replicationpackage-2026-saner-llm-based-flakiness-classification).

This project leverages third-party components licensed under the "SAP Developer License" and "Nvidia Customer Use License".
