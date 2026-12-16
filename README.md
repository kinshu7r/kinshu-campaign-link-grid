# Campaign Link Grid

Build a consistent set of campaign URLs for a launch, listing or creative batch without deploying anything.

## Run

Use Python 3.10 or later. Projects that use named time zones require the system IANA time-zone database or the optional Python tzdata package. From this project directory, run:

```sh
python3 scripts/run.py example.json
python3 check.py
```

Copy `example.json` and replace its values with your own. The tool prints JSON to standard output. Malformed input exits with status 2 and a message on standard error. All provided examples are synthetic.

## Input and output

Specify a destination `url`, a `campaign`, and `links` each with `source`, `medium`, and `content`. Ordinary query pairs and fragments are preserved semantically. Existing supported UTM keys are replaced. Duplicate generated URLs are rejected. The tool produces links locally and performs no URL requests.

Original implementation for Kinshu.ai. Runtime uses the Python standard library. The data and files stay local when the command is run locally.
