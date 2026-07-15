# Copyright lowRISC contributors.
# Licensed under the Apache License, Version 2.0, see LICENSE for details.
# SPDX-License-Identifier: Apache-2.0

import jsonschema

try:
    import json
    with open('tool_schema.json', 'r') as schema_file:
        schema = json.load(schema_file)

    with open('valid_tool_data.json', 'r') as valid_data_file:
        valid_data = json.load(valid_data_file)

    with open('invalid_tool_data.json', 'r') as invalid_data_file:
        invalid_data = json.load(invalid_data_file)
except FileNotFoundError:
    print('Error: The schema or one of the data files were not found.')
    exit(1)
except json.JSONDecodeError:
    print('Error: Failed to decode JSON from the file.')
    exit(2)

try:
    jsonschema.validate(instance=valid_data, schema=schema)
except jsonschema.ValidationError:
    print('Valid data should not be marked as invalid.')
    exit(3)

try:
    jsonschema.validate(instance=invalid_data, schema=schema)
except jsonschema.ValidationError:
    # Test passed as invalid data is supposed to throw this error.
    print('JSON schema test passed.')
    exit(0)

print('Invalid data should not be marked as valid.')
exit(4)
