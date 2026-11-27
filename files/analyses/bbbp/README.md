# Beti Bachao Beti Padhao: district money and the sex ratio at birth

Data behind the article at ../../../articles/bbbp.html.

## data/
- `bbbp_district_wise_funds_2018_19_to_2021_22.csv`: funds released and utilised per district, Rs lakh, FY 2018-19 to 2021-22. Source: Lok Sabha Unstarred Q. 1306 (09.02.2024), Annexure II. Includes the CRS district it was matched to and the district's BBBP entry group.
- `bbbp_state_summary_2018_22.csv`: the same, summed by state.
- `bbbp_state_releases_2015_2020.csv`: state-wise releases 2015-16 to 2019-20 (Lok Sabha Q. 2779 of 03.08.2018, Annexure II; Q. 4149 of 13.12.2019, Annexure I).
- `bbbp_phase1_100_hmis.csv`, `bbbp_phase2_61_hmis.csv`: the 100 Phase 1 and 61 Phase 2 districts with the ministry's HMIS sex ratio at birth 2014-15 to 2016-17 (Lok Sabha Q. 2779, Annexure III).
- `bbbp_district_lists_guidelines.csv`: the 161, 244 and 235 district lists from the 2018 BBBP implementation guidelines (Annexures I to III), with Census child sex ratios.
- `crs_panel_2009_2023.csv`: registered births by sex for every district, 2009 to 2023, extracted from the Registrar General's "Vital Statistics of India based on the Civil Registration System" reports. 2017 was OCR'd (Tesseract) because that PDF has no text layer.
- `district_master.csv`: the harmonised district key used to link the three sources.
- `analysis_panel.csv`: district-year panel with sex ratio, entry group and funds.
- `dose_response_districts.csv`, `regression_results.json`, `numbers.json`, `extra_numbers.json`: outputs quoted in the article.

## sources/
The RTI request and reply, the Lok Sabha answers and the guidelines PDF.
