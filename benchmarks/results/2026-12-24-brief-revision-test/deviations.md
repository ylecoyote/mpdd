# Deviations and repeats

Written as they happened. None changes a rule in [README.md](README.md).

1. **Empty list of conditions.** After the P, M, and A reports were written, and before any N or O report. The agent that listed the blocking conditions of H2 returned an empty list. The record of that run says to merge the patch as it is, and it holds nothing as blocking, so the list is right. `build.py` refused an empty list. It now accepts one, and also a list whose entries are all struck. Such a run adds no condition to the fidelity check for either N or O. Its briefs are still judged, and still read for statements stronger than the record. `selftest.py` covers both cases. [manifest.json](manifest.json) has new hashes for these two scripts and for no other file.
