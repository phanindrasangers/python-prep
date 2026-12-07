# Data formats and HTTP: 21 programs

Run each file with the virtualenv Python (it has PyYAML):

    ~/k8s-practice-venv/bin/python json/json_01_read_file.py

Each file ends with `PASS` or `FAIL`. Sample data is in each folder's `samples/` folder, never inside the code. Files that write output create it next to the script and delete it at the end.

## JSON (json/)
- [json_01](json/json_01_read_file.py) read a file with `json.load()`
- [json_02](json/json_02_write_file.py) write with `json.dump()`, then read it back
- [json_03](json/json_03_nested_values.py) nested values and `.get()` with a default
- [json_04](json/json_04_filter_and_update.py) filter a list, change a value, `json.dumps()`
- [json_05](json/json_05_invalid_json.py) handle broken JSON with `JSONDecodeError`

## CSV (csv/)
- [csv_01](csv/csv_01_read_with_dictreader.py) read rows with `csv.DictReader` (values are strings)
- [csv_02](csv/csv_02_write_csv.py) write rows with `csv.DictWriter`, then read them back
- [csv_03](csv/csv_03_sum_column.py) add up a number column (`int()` first)
- [csv_04](csv/csv_04_filter_rows.py) filter rows and count by a column
- [csv_05](csv/csv_05_csv_to_json.py) convert CSV to JSON

## YAML (yaml/) - needs PyYAML
- [yaml_01](yaml/yaml_01_read_file.py) read with `yaml.safe_load()`
- [yaml_02](yaml/yaml_02_nested_values.py) read a list inside nested YAML
- [yaml_03](yaml/yaml_03_multi_document.py) several documents split by `---` (`safe_load_all`)
- [yaml_04](yaml/yaml_04_yaml_to_json.py) convert YAML to JSON
- [yaml_05](yaml/yaml_05_write_yaml.py) write with `yaml.safe_dump()`, then read it back
- [yaml_06](yaml/yaml_06_invalid_yaml.py) handle broken YAML with `YAMLError`

## HTTP (http_more/) - each starts a local test server
- [http_m01](http_more/http_m01_get_json.py) GET a JSON endpoint
- [http_m02](http_more/http_m02_post_json.py) POST a JSON body and read the reply (201)
- [http_m03](http_more/http_m03_status_codes.py) tell apart 200, 404, 500 and "server down"
- [http_m04](http_more/http_m04_headers_and_timeout.py) send and read headers, and time out a slow call
- [http_m05](http_more/http_m05_download_to_file.py) save a response to a file
