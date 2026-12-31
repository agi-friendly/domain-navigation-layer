# Resolve a local path

`scripts/dnl/paths.py` is a read-only, opt-in resolver for one token in
local `PATHS.json`. It does not modify the map, Git, or DNL indexes.

Example (fictional data):

```json
{
  "sample": "/home/example/work/sample",
  "notes": null
}
```

```sh
python3 scripts/dnl/paths.py '{@sample}/src'
```

For another DNL root, add `--root /home/example/dnl`. The tool reports the
resolved existing path or a usage error without guessing a replacement.
Credentials, repository scans, cloning and Git remote requests are out of
scope. UNC/device paths and incompatible OS path syntax are rejected before
directory probes. A mapped drive or mounted filesystem can involve OS-level
network I/O; selecting it is a user choice, not a physical-locality guarantee. If shared config specifies a remote identity, verification reads
the selected checkout's local root and origin metadata. If a single valid
origin differs, a matching local `upstream` can explain a possible fork.
This still exits with a usage error and prints no resolved path. Confirm
the intended checkout. A fork needs its own reviewed identity and binding.
Do not relabel it by changing Git remotes or suppressing the check.

Ordinary query, tree and QA deliberately keep logical links independent
of local mappings. The Python 3.9+ runtime requires no TOML installation.
