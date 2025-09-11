## Data Analysis With Python course (2024-2025)

This repo contains solutions for exercises.

Project work lives in another repo: [Fossil data analysis](https://github.com/thefl0ur/fossil_data_analysis)

### Setup

While I don't want to install locally anaconda, I go with DevContainers.

1. From root folder execute script to download `tcm cli`

```bash
./.scripts/download_tmc.sh 
```

2. Login via `tmc`, this is needed for obtaining credentials which we now should mount into container

3. After that you can download course material into current folder - this makes life easier.

```bash
./tmc download -c mooc-data-analysis-with-python-2024-2025 -d
```

4. Now you can work with inside the container.

### How to test/submit

```bash
./tmc test ./mooc-data-analysis-with-python-2024-2025/part01-e01_hello_world
```
