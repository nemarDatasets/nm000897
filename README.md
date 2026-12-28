[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000897-blue)](https://doi.org/10.82901/nemar.nm000897)

# fNIRS-Respiration-ECG (Adub, 2024)

This BIDS conversion contains raw forehead fNIRS intensities and respiratory task markers for 11 participants. ECG and respiration waveforms remain at the source.

## Source

Adub, Navid (2024). *fNIRS-Respiration-ECG*. Mendeley Data, V1.
https://data.mendeley.com/datasets/p74nyzt979/1 · https://doi.org/10.17632/p74nyzt979.1

The source is licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/) (CC-BY-4.0). Please credit the source and identify this conversion when reusing it.

## Recording coverage

All 11 participant folders in the single source archive contribute one continuous SNIRF recording each. The 11 recordings span 3.751 hours at the original 10 Hz. Each combines the unscaled integer intensities from `S1D1_730.txt` and `S1D1_850.txt`. The two amplitude channels represent a single source-detector pair at Fpz measured at 730 and 850 nm. Physical units and measured optode coordinates are unavailable.

The current tree omits the original `data.zip` and all native text files, including acquisition timestamps. The conversion excludes the 11 ECG and respiration tables (`external_sensor.txt`), the 22 derived haemoglobin tables (`S1D1_HbO.txt` and `S1D1_HbR.txt`) and macOS metadata. The SNIRF date and time fields read `unknown`. Earlier commits referenced the original archive.

## File layout

Each participant directory contains a `nirs` directory with one SNIRF recording, a recording sidecar, channels, optodes, coordinate metadata and events. The root participant table lists the 11 labels. The derivatives directory contains a template montage and a NeuralReport quality summary.

## Events

`task-breathing` denotes the respiratory task. The 11 `Stimulus.txt` files yield 12 marker pulses. The first pulse in each recording marks `respiratory_task_start`. One additional pulse is labelled `stimulus` because its meaning is unspecified. Durations measure pulse width. The conversion assumes a 10 Hz marker rate because each marker series has two more samples than its intensity series. Onsets subtract the 0.6 s fNIRS delay stated in the source record.

## Equipment and montage

Mendeley V1 identifies the Fpz location, the 10 Hz sampling rate and the respiratory task. The montage derivative uses a template Fpz location. The SNIRF fields `ManufacturerName` and `Model` are conversion annotations drawn from [Adib et al. (2025)](https://doi.org/10.4103/jmss.jmss_48_24). That paper describes an Oxymap124 system at the University of Tehran NIR laboratory and a 25 mm optode separation. The instrument and spacing for the deposited recordings remain unverified.

## Ethics

The companion paper (Adib et al., doi:10.4103/jmss.jmss_48_24, PMC12105807) describes 15 participants; Mendeley V1 contains recordings for 11 people from the same forehead fNIRS, lead I ECG and chest-band breathing-task protocol. The following verbatim statements are taken from the companion paper.

From [Materials and Methods, Participants](https://pmc.ncbi.nlm.nih.gov/articles/PMC12105807/):

> The experiments in this study have an ethics code of IR.UT.SPORT.REC.1402.102 from the research ethics committees of the University of Tehran, faculty of sport sciences and health.

> All participants were fully informed about the experiment and provided written consent before the commencement of the study.
