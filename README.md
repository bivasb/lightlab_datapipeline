# Training Data Transfer Utilities

**Prepare organized video datasets without manually copying and counting every clip.**

For computer vision and media pipeline engineers. Python utilities for copying, converting, and tallying video training data.

## How it works

```mermaid
flowchart TD
    A[Project episode folders] --> B[Locate source clip versions]
    B --> C{Conversion required?}
    C -->|No| D[Copy clip]
    C -->|Yes| E[FFmpeg conversion]
    D --> F[Destination dataset]
    E --> F
    F --> G[Count clips and total duration]
    B --> H[Local transfer log]
```

## 🧩 Tools

| Script | Purpose |
| --- | --- |
| `light_xfer.py` | Find source versions, copy or convert clips, and log a summary |
| `light_xfer_tally.py` | Count clips and report total duration |

## 🚀 Set up locally

```sh
git clone https://github.com/bivasb/lightlab_datapipeline.git
cd lightlab_datapipeline
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Install FFmpeg separately and put it on your system path. The scripts expect a project/episode/sequence/shot directory layout. Configure your own roots below, then run against a small disposable dataset copy first. `LIGHTLAB_PROJECT_ROOT` is the project folder containing `episodes/`; `LIGHTLAB_DEST_ROOT` is the destination project folder. Set `LIGHTLAB_DATASET_ROOT` to its `episodes/` folder for the tally script.

```sh
export LIGHTLAB_PROJECT_ROOT="/path/to/source-project"
export LIGHTLAB_DEST_ROOT="/path/to/output-project"
export LIGHTLAB_DATASET_ROOT="$LIGHTLAB_DEST_ROOT/episodes"
python light_xfer.py
python light_xfer_tally.py
```

## 🔒 Data privacy

Keep real datasets, transfer logs, local paths, and production identifiers outside Git. Transfer logs now default to `~/.local/state/lightlab-datapipeline/`; override this with `LIGHTLAB_LOG_DIR`. `.gitignore` excludes generated logs, environment files, datasets, and movie clips. Seven production logs were removed from the current tree; older commits still contain those logs and paths. Repository history has not been sanitized.

## License

Original code is provided under the [MIT license](LICENSE). Third-party components and media retain their own licenses and rights.