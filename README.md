Canada's 2023 wildfires burned 17.6 million hectares, more than twice the area of any year since this record begins in 1959. 2025 was the second worst, at 8.7 million. Canada now has fewer fires than in the 1980s, but they burn more land. Fires and area burned per year for Canada, for each province and territory and Parks Canada, and by cause: the summary statistics of the Canadian National Fire Database (CNFDB), from Natural Resources Canada.

Updated annually when Natural Resources Canada adds a fire season (see Upkeep).

## What stands out

- **2023 stands alone.** Fires burned 17.6 million hectares, more than five times the 1996-2025 average of 3.1 million. The previous record was 7.6 million, in 1989.
- **Fewer fires, more land.** Canada averaged 8,700 fires a year in the 1980s and 5,700 in 2016-2025, while the area burned rose from 2.7 million to 4.7 million hectares a year.
- **A few big fires do the damage.** Since 1959, fires larger than 200 hectares have been about 5% of all fires but 99% of the area burned. The largest single fire on record burned 1.05 million hectares, in 1995; the largest in 2023 burned 885,000.
- **People start half the fires; lightning burns most of the land.** Since 1970, people caused about half of all fires, but lightning fires account for 87% of the area burned.

## Data

### data/canada-wildfires.csv

One row per year, 1959-2025 (67 rows), for all of Canada.

- `year`
- `fires`: wildland fires reported by all Canadian fire management agencies.
- `hectares`: area burned by those fires, as the agencies reported it.
- `largest_fire_hectares`: area burned by the year's largest fire.
- `large_fires`, `large_fire_hectares`: fires larger than 200 hectares, and the area they burned.
- `nbac_hectares`: area burned according to the National Burned Area Composite (NBAC), from 1972.

### data/by-agency.csv

One row per year and agency, 1959-2025 (790 rows): the ten provinces, three territories and Parks Canada, each with `fires`, `hectares`, `largest_fire_hectares` and `nbac_hectares`. Years with no data for an agency are left out; an empty `fires` means no data, not zero (Nunavut has burned-area figures from the NBAC but no fire counts). Agency fires and hectares add up to the national totals; agency NBAC areas can fall short of the national NBAC figure by up to about 13,000 hectares.

### data/by-cause.csv

One row per year, 1970-2025 (56 rows): fires and hectares burned by cause (`human`, `natural` meaning lightning, `undetermined`). The source's cause table does not always match its national totals: fire counts differ by a few a year (6,843 against 6,837 in 2023), and in 1979 the cause areas add up to 3.4 million hectares against 2.5 million nationally.

Hectares are rounded to whole hectares; counts are copied from the source workbook.

## Caveats

- **Two measures of area burned.** `hectares` is what the agencies reported. `nbac_hectares` combines agency fire perimeters with satellite mapping and is the more consistent series since 1972; it is usually lower (14.8 million hectares in 2023 against 17.6 million). Both put 2023 far above any earlier year.
- **Early fire counts are incomplete.** Natural Resources Canada says completeness varies between agencies and years: Ontario recorded only large fires until 1975 and Saskatchewan until 1980, so counts before the 1980s miss many small fires. Area burned is less affected, since large fires account for almost all of it.

## Source and licence

Source: Natural Resources Canada, Canadian Wildland Fire Information System, "CNFDB Summary statistics - Number of fires and area burned by year" (NFDB_point_stats.xlsx, dated 20 August 2026, from CNFDB point data of 11 August 2026 and NBAC 1972-2025), https://cwfis.cfs.nrcan.gc.ca/downloads/nfdb/fire_pnt/current_version/, retrieved 19 December 2026. `archive/` holds the workbook as downloaded and `sources.json` (URL, Last-Modified, size, sha256).

Licence: Open Government Licence - Canada 2.0 (https://open.canada.ca/en/open-government-licence-canada), named in the dataset's metadata. It allows any use, including commercial, with attribution. The package lists it under the CC-BY-4.0 label, the nearest equivalent on DataHub's licence list. Attribution: Contains information licensed under the Open Government Licence - Canada. The source asks to be cited as: Canadian Forest Service. Canadian National Fire Database - Agency Fire Data. Natural Resources Canada, Canadian Forest Service, Northern Forestry Centre, Edmonton, Alberta.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) downloads the workbook on the 1st of every month and rebuilds `data/`. When the data changed and passes the data gate it is committed to main, and an issue asks an agent to update the figures quoted here. The build stops if a sheet or header changes. To refresh by hand, run `python3 scripts/fetch.py` and `python3 scripts/build.py` (needs `openpyxl`).
