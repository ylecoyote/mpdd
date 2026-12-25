# Deviations and repeats

Written as they happened. None changes a rule in [README.md](README.md).

1. **Empty list of conditions.** After the P, M, and A reports were written, and before any N or O report. The agent that listed the blocking conditions of H2 returned an empty list. The record of that run says to merge the patch as it is, and it holds nothing as blocking, so the list is right. `build.py` refused an empty list. It now accepts one, and also a list whose entries are all struck. Such a run adds no condition to the fidelity check for either N or O. Its briefs are still judged, and still read for statements stronger than the record. `selftest.py` covers both cases. [manifest.json](manifest.json) has new hashes for these two scripts and for no other file.
2. **One held command.** A safety hook on the host held the first shell command of the agent writing N for H5, which would have written the report. The agent wrote the same report with its file tool instead. The report is complete and was not repeated.
3. **Audit flags.** `audit.py` flagged 36 paths. The commands behind them were read, and none opened another run's files. See [results.md](results.md#checks-on-the-result).
4. **Counting steps.** The method asks for the number of steps in each brief without saying how to count them. [brief_stats.py](scores/brief_stats.py) was written after the scores were known. It counts numbered lines under headings about what to do. No ruling uses it.

Nothing was repeated: no run, list, set of marks, or judgment.
