# Training Data Transfer Utilities

Python utilities for copying, converting, and tallying video training data.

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
python -m pip install moviepy
```

Install FFmpeg separately and put it on your system path. The scripts expect a particular project/shot directory layout. Review the source and destination roots and configure your own paths before running against a small disposable dataset copy. The current `requirements.txt` is empty.

```sh
python light_xfer.py
python light_xfer_tally.py
```

## 🔒 Data privacy

Keep real datasets, transfer logs, local paths, and production identifiers outside Git. Existing historical logs need a separate review; this documentation does not assert that repository history has been sanitized.

## License

Original code is provided under the [MIT license](LICENSE). Third-party components and media retain their own licenses and rights.
