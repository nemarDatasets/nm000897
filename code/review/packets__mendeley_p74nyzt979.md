# Review packet: mendeley_p74nyzt979

- cid: mendeley:p74nyzt979 | family: txt | census format: txt | device: unknown | licence: CC-BY-4.0 | census hours  | census participants 
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/mendeley_p74nyzt979/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/aa4f7f81e7/scripts/fnirs_bids (commit aa4f7f81e7)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/aa4f7f81e7/scripts/fnirs_bids/configs/mendeley_p74nyzt979.json

## Gate report
```json
{
 "id": "mendeley_p74nyzt979",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 288,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 187,
   "warning:JSON_KEY_RECOMMENDED": 100,
   "warning:TOO_FEW_AUTHORS": 1
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 11,
  "ok": 11,
  "data_exact": 11,
  "n_times_ok": 11,
  "time_equal": 11,
  "mne_ok": 11
 },
 "events": {
  "expected": 12,
  "tsv": 12,
  "src_stim_rows": 0,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0,
  "onsets_beyond_recording": 0,
  "onset_unparsable": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 73,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 73,
 "bytes": 3547914,
 "subjects": 11,
 "hours": 3.751,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format table; formats seen {'duplicates_by_fingerprint': 0, 'added_from_archive_listing': 22}; selected 11; ok 11; fail 0; subjects 11 (census measured unknown); hours 3.751; subject rules {'auto:folder': 11}
- errors: 0
- first and last recordings (of 11):
  - {"bids": "sub-01/nirs/sub-01_task-breathing_nirs.snirf", "n_times_src": 12343, "n_times_out": 12343, "n_ch_src": 2, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 1, "events_from": "events_fixed", "fs": 10.0, "duration_s": 1234.3, "pos_dim": 0, "mne_ok": true, "notes": ["one recording released as 2 files (raw730, raw850); channels merged, time from the first file", "signal table without a probe layout: source/detector indices are the table channel numbers", "time = sample index / 10 Hz (Mendeley Data record p74nyzt979 description: 'The sampling frequency of fNIRS is 10 Hz'; paper Adib et al. 2025 (doi:10.4103/jmss.jmss_48_24, PMC12105807, Data acquisition protocol): 'A sampling rate of 10 Hz was set for data recording')", "events.tsv from the release Stimulus.txt of the subject (0/1 per line), read in Job g3c-p74n-insp2 and written through the dataset config (even
  - {"bids": "sub-10/nirs/sub-10_task-breathing_nirs.snirf", "n_times_src": 12246, "n_times_out": 12246, "n_ch_src": 2, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 1, "events_from": "events_fixed", "fs": 10.0, "duration_s": 1224.6, "pos_dim": 0, "mne_ok": true, "notes": ["one recording released as 2 files (raw730, raw850); channels merged, time from the first file", "signal table without a probe layout: source/detector indices are the table channel numbers", "time = sample index / 10 Hz (Mendeley Data record p74nyzt979 description: 'The sampling frequency of fNIRS is 10 Hz'; paper Adib et al. 2025 (doi:10.4103/jmss.jmss_48_24, PMC12105807, Data acquisition protocol): 'A sampling rate of 10 Hz was set for data recording')", "events.tsv from the release Stimulus.txt of the subject (0/1 per line), read in Job g3c-p74n-insp2 and written through the dataset config (even
  - {"bids": "sub-11/nirs/sub-11_task-breathing_nirs.snirf", "n_times_src": 12051, "n_times_out": 12051, "n_ch_src": 2, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 2, "events_from": "events_fixed", "fs": 10.0, "duration_s": 1205.1, "pos_dim": 0, "mne_ok": true, "notes": ["one recording released as 2 files (raw730, raw850); channels merged, time from the first file", "signal table without a probe layout: source/detector indices are the table channel numbers", "time = sample index / 10 Hz (Mendeley Data record p74nyzt979 description: 'The sampling frequency of fNIRS is 10 Hz'; paper Adib et al. 2025 (doi:10.4103/jmss.jmss_48_24, PMC12105807, Data acquisition protocol): 'A sampling rate of 10 Hz was set for data recording')", "events.tsv from the release Stimulus.txt of the subject (0/1 per line), read in Job g3c-p74n-insp2 and written through the dataset config (even
  - {"bids": "sub-08/nirs/sub-08_task-breathing_nirs.snirf", "n_times_src": 12254, "n_times_out": 12254, "n_ch_src": 2, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 1, "events_from": "events_fixed", "fs": 10.0, "duration_s": 1225.4, "pos_dim": 0, "mne_ok": true, "notes": ["one recording released as 2 files (raw730, raw850); channels merged, time from the first file", "signal table without a probe layout: source/detector indices are the table channel numbers", "time = sample index / 10 Hz (Mendeley Data record p74nyzt979 description: 'The sampling frequency of fNIRS is 10 Hz'; paper Adib et al. 2025 (doi:10.4103/jmss.jmss_48_24, PMC12105807, Data acquisition protocol): 'A sampling rate of 10 Hz was set for data recording')", "events.tsv from the release Stimulus.txt of the subject (0/1 per line), read in Job g3c-p74n-insp2 and written through the dataset config (even
  - {"bids": "sub-09/nirs/sub-09_task-breathing_nirs.snirf", "n_times_src": 12253, "n_times_out": 12253, "n_ch_src": 2, "data_exact": true, "time_equal": true, "events_src": 0, "events_tsv": 1, "events_from": "events_fixed", "fs": 10.0, "duration_s": 1225.3, "pos_dim": 0, "mne_ok": true, "notes": ["one recording released as 2 files (raw730, raw850); channels merged, time from the first file", "signal table without a probe layout: source/detector indices are the table channel numbers", "time = sample index / 10 Hz (Mendeley Data record p74nyzt979 description: 'The sampling frequency of fNIRS is 10 Hz'; paper Adib et al. 2025 (doi:10.4103/jmss.jmss_48_24, PMC12105807, Data acquisition protocol): 'A sampling rate of 10 Hz was set for data recording')", "events.tsv from the release Stimulus.txt of the subject (0/1 per line), read in Job g3c-p74n-insp2 and written through the dataset config (even
- aggregates over recordings: {'data_exact': 11, 'time_equal': 11, 'mne_ok': 11, 'optodes_differ_from_first_run': 0, 'pos_dim_0': 11, 'events_from_events_fixed': 11}

## Tree (top level + first subject; tree total 73 files)
- .git
- .gitignore
- .nemar
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-01
- sub-02
- sub-03
- sub-04
- sub-05
- sub-06
- sub-07
- sub-08
- sub-09
- sub-10
- sub-11
- task-breathing_events.json
- sub-01/nirs/sub-01_task-breathing_nirs.snirf
- sub-01/nirs/sub-01_task-breathing_events.tsv
- sub-01/nirs/sub-01_coordsystem.json
- sub-01/nirs/sub-01_task-breathing_nirs.json
- sub-01/nirs/sub-01_task-breathing_channels.tsv

## dataset_description.json
```
{
  "Name": "Single-channel forehead fNIRS with ECG and respiration during paced breathing (Adib et al. 2025)",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "Adub, Navid"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.17632/p74nyzt979.1",
    "https://data.mendeley.com/datasets/p74nyzt979",
    "https://doi.org/10.4103/jmss.jmss_48_24"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "aa4f7f81e7",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.17632/p74nyzt979.1",
      "URL": "https://data.mendeley.com/datasets/p74nyzt979"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.4103/jmss.jmss_48_24)."
}

```
## participants.tsv
```
participant_id
sub-01
sub-02
sub-03
sub-04
sub-05
sub-06
sub-07
sub-08
sub-09
sub-10
sub-11

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  }
}

```
## README
```
# Single-channel forehead fNIRS with ECG and respiration during paced breathing (Adib et al. 2025)

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Source

- Repository: mendeley (mendeley:p74nyzt979)
- Dataset DOI: https://doi.org/10.17632/p74nyzt979.1
- URL: https://data.mendeley.com/datasets/p74nyzt979
- Creators (repository metadata): Adub, Navid
- Publication year: 2024
- Licence stated by the source: CC-BY-4.0
- Associated paper: doi:10.4103/jmss.jmss_48_24 [dataset config (reviewed)]

## Contents of this copy

- Recordings converted: 11 of 11 selected (table files in the release); subjects: 11; total duration: 3.751 h.
- fNIRS recording files found by the census, by format: {}. Only the table files were converted.
- 22 files were selected from the archive's own member list, because the census inventory lists at most 3000 entries of this release.
- Other files in the release, not converted (file type: count, from the census inventory): {'ds_store': 12, '': 1}. They stay available from the source repository.
- Converted: the raw 730 nm and 850 nm intensities (S1D1_730.txt, S1D1_850.txt) of all 11 subjects, and Stimulus.txt as events. Not converted (stay available from the source): S1D1_HbO.txt and S1D1_HbR.txt (per-sample values near 10 computed from the same channel by the depositors; method and unit not stated), external_sensor.txt (ECG, 100 samples per row, lead I AD8232, about 661 Hz, plus 1 respiration sample per row from a chest band, about 6.61 Hz, per the Mendeley description; the rows are not time-stamped against the fNIRS samples), and the macOS .DS_Store / __MACOSX entries.
- Tasks (BIDS task labels): breathing.
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWAMPLITUDE': 22}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 11 converted subjects. Only participant_id is given as a column; see the notes below for what the release states about the participants.
- One BIDS subject per release folder data/<n> (n = 1..11, labels zero-padded to two digits). The release has no demographics; the paper reports 15 healthy adults (males and females, mean age 27 +/- 3.1 years), of whom 11 are in the release.

## Conversion

- signal tables were written to SNIRF 1.1. Raw light-intensity columns became CW amplitude channels (SNIRF dataType 1, one channel per source-detector pair and wavelength); values are unchanged. The tables carry no probe pair list, so source/detector indices are the channel numbers of the export (S<k>_D<k>), not optode identities; no positions are stored (optodes n/a).
- Each subject folder holds the raw light intensity of the single fNIRS channel S1-D1 at 730 nm (S1D1_730.txt) and 850 nm (S1D1_850.txt): plain text, one integer per line, one line per sample at 10 Hz (12051-12343 samples, 1205-1234 s per subject); both files of a subject have the same number of lines. The two files are merged into one recording (channels S1_D1 730 and S1_D1 850).
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 11 of 11 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: events.tsv from the release Stimulus.txt of the subject (0/1 per line), read in Job g3c-p74n-insp2 and written through the dataset config (events_fixed): onset = (index of the first line of each run of 1s) / 10 Hz - 0.6 s, duration = length of that run of 1s / 10 Hz; one recording released as 2 files (raw730, raw850); channels merged, time from the first file; signal table without a probe layout: source/detector indices are the table channel numbers; time = sample index / 10 Hz (Mendeley Data record p74nyzt979 description: 'The sampling frequency of fNIRS is 10 Hz'; paper Adib et al. 2025 (doi:10.4103/jmss.jmss_48_24, PMC12105807, Data acquisition protocol): 'A sampling rate of 10 Hz was set for data recording').

## Data provenance

Acquisition facts that the recording files do not state, with where each value comes from. Confidence: stated (the release), paper (associated paper), device-spec (manufacturer specification of the named model), software-convention (documented export convention of the software that wrote the files), derived-from-data (a test on the data).

| Fact | Value | Source | Quote | Confidence |
|---|---|---|---|---|
| Wavelengths (nm) | 730.0, 850.0 | release data.zip file names data/<n>/S1D1_730.txt and S1D1_850.txt (11 subject folders, Job g3c-p74n-insp); paper Adib et al. 2025, J Med Signals Sens, doi:1... | This system uses light sources emitting at wavelengths of 730 nm and 850 nm. | stated |
| Sampling frequency (Hz) | 10.0 | Mendeley Data public API https://data.mendeley.com/public-api/datasets/p74nyzt979 (description); paper PMC12105807 Data acquisition protocol | The sampling frequency of fNIRS is 10 Hz (Mendeley description); A sampling rate of 10 Hz was set for data recording. (paper) | stated |
| Device | Oxymap124 fNIRS system (NIR laboratory, University of Tehran) | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12105807/fullTextXML (Methods > Data acquisition protocol) | In this study, the Oxymap124 fNIRS system of the NIR laboratory of the University of Tehran was employed for data acquisition. | paper |
| Channel kinds | raw CW light intensity (SNIRF dataType 1, NIRSCWAMPLITUDE), 2 channels = one ... | release data.zip S1D1_730.txt / S1D1_850.txt, read in Job g3c-p74n-insp2 (log logs/g3c-p74n-insp2.log) | subject 1: S1D1_730 lines 12343 min 16431 max 23479; S1D1_850 lines 12343 min 7819 max 19747 (integers, no zeros); all 11 subjects 7219-30438 | derived-from-data |
| Channel layout | plain text, one value per line, one line per sample, one file per wavelength ... | release data.zip (Mendeley file data.zip, sha256 59cda0a27b934ecee3a3149a8d88fa34653c24e2b54213cdc7b94b593d4cd8dc), Jobs g3c-p74n-insp and g3c-p74n-insp2 | data/9/S1D1_850.txt lines 12253 / 18730 / 19002 / 19329 ...; Stimulus values {0: 12318, 1: 27}, transitions [87, 114] (subject 1) | stated |
| Montage | a single fNIRS channel at Fpz (10-20 system), source-detector distance 25 mm | Mendeley description; paper PMC12105807 Data acquisition protocol | Only one fNIRS channel positioned at the midline (Fpz) on the 10-20 system wit
```
## sample sub-01/nirs/sub-01_task-breathing_nirs.json
```
{
  "TaskName": "breathing",
  "SamplingFrequency": 10.0,
  "NIRSChannelCount": 2,
  "NIRSSourceOptodeCount": 1,
  "NIRSDetectorOptodeCount": 1,
  "RecordingDuration": 1234.3,
  "RecordingType": "continuous",
  "Manufacturer": "NIR laboratory, University of Tehran",
  "ManufacturersModelName": "Oxymap124",
  "TaskDescription": "Paced (controlled) breathing task (paper Adib et al. 2025, Task): 60 s rest, a 250 s breathing-control block, 30 s rest, a second 250 s breathing-control block, then the same sequence repeated; participants inhaled and exhaled following a vertical bar and inhale/exhale text on a screen, at respiration intervals of 3.5, 4.75, 6, 7.25 and 8.5 s (each 50 s step at a constant rate). ECG (lead I, AD8232) and respiration (chest-band strain gauge) were recorded at the same time (not converted, see README).",
  "NIRSPlacementScheme": "one source-detector pair at Fpz (10-20 system), source-detector distance 25 mm (paper Adib et al. 2025)",
  "FactsProvenance": {
    "wavelengths": {
      "Value": [
        730.0,
        850.0
      ],
      "Confidence": "stated",
      "Source": "release data.zip file names data/<n>/S1D1_730.txt and S1D1_850.txt (11 subject folders, Job g3c-p74n-insp); paper Adib et al. 2025, J Med Signals Sens, doi:10.4103/jmss.jmss_48_24 (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12105807/fullTextXML, Data acquisition protocol)",
      "Quote": "This system uses light sources emitting at wavelengths of 730 nm and 850 nm.",
      
```
## sample sub-01/nirs/sub-01_task-breathing_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 730	NIRSCWAMPLITUDE	S1	D1	730.0	n/a	good
S1_D1 850	NIRSCWAMPLITUDE	S1	D1	850.0	n/a	good

```
## sample sub-01/nirs/sub-01_task-breathing_events.tsv
```
onset	duration	trial_type	value
8.1	2.7	respiratory_task_start	n/a

```
## sample sub-01/nirs/sub-01_optodes.tsv
```
name	type	x	y	z	template_x	template_y	template_z
S1	source	n/a	n/a	n/a	n/a	n/a	n/a
D1	detector	n/a	n/a	n/a	n/a	n/a	n/a

```
## sample sub-01/nirs/sub-01_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "n/a",
  "NIRSCoordinateSystemDescription": "The source file stores no optode positions; optodes.tsv coordinates are n/a."
}

```
