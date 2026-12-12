---
title: {{ project_name }}
sdk: docker
app_port: 7860
pinned: false
---

# {{ project_name }}

{{ project_description }}

[![Open in molab](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/{{ project_author }}/{{ project_name|lower|replace(' ', '-') }}/blob/main/notebooks/demo_drug_discovery.py)

## Local

```bash
pixi install
pixi run edit
```

## Use this as a Copier template

```bash
copier copy <this-repo-url> <new-project-dir>
```

Or locally:

```bash
copier copy . ../my-new-project
```


# MyBinder
[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/{{ project_author }}/{{ project_name|lower|replace(' ', '-') }}/HEAD?urlpath=lab)

# Hugging Face Spaces
[![Open in HF](https://huggingface.co/datasets/huggingface/badges/resolve/main/open-in-hf-spaces-sm.svg)](https://huggingface.co/spaces/{{ project_author }}/{{ project_name|lower|replace(' ', '-') }})
