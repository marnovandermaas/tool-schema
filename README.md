# Tool version schema

This is a machine and human readable schema for specifying tools in a project.

## Python test

Set up your Python virtual environment:
```sh
uv venv
uv sync --all-extras
```

Enter the environment and run the validate script:
```sh
source .venv/bin/activate
python json_schema_validate.py
```

It should output: "JSON schema test passed."

## Node test

Tested with ajv: `npm install -g ajv-cli`

```
> ajv --spec=draft2020 -s tool_schema.json -d valid_tool_data.json
valid_tool_data.json valid
```

```
> ajv --spec=draft2020 -s tool_schema.json -d invalid_tool_data.json
invalid_tool_data.json invalid
[
  {
    keyword: 'required',
    dataPath: '[1]',
    schemaPath: '#/items/required',
    params: { missingProperty: 'version' },
    message: "should have required property 'version'"
  }
]
```

## Contributing

Feel free to open an issue if there is something you would like to change in this repository.
Do not open a pull request unless agreed to in an issue first.

## Licensing

Unless otherwise noted, everything in this repository is covered by the Apache License, Version 2.0 (see [LICENSE](LICENSE) for full text).

DONOTMERGE
