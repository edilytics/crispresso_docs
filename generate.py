import urllib.request
import json

def download_and_parse_args_json(json_url='https://raw.githubusercontent.com/pinellolab/CRISPResso2/master/CRISPResso2/args.json', json_file_name='args.json'):
    with urllib.request.urlopen(json_url) as fh:
        response = fh.read().decode('utf-8')
        return json.loads(response)


def loop_over_args_json(args_dict):
    args = download_and_parse_args_json()
    for key, value in args.items():
        print(key, value)


def get_tool_dict(args_dict, tool_name):
    sub_dict = {}
    for key, value in args_dict["CRISPResso_args"].items():
        if tool_name in value["tools"]:
            sub_dict[key] = value
    return sub_dict

def create_tool_parameter_markdown(tool, sub_dict):
    with open(f'./src/suite/{tool.lower()}/parameters.md', 'w') as fh:
        fh.write(f'# CRISPResso{tool if tool != "Core" else ""} Parameters\n\n')
        for key, value in sub_dict.items():
            if value['help'] == 'SUPPRESS':
                continue
            value['help'] = value['help'].replace('R|', '').replace('%%', '%')

            if 'name' in value:
                name = f'{value["name"]}'
            else:
                name = key.replace('_', ' ').title()

            if value['keys'][0][0] != '-' and len(value['keys']) == 1:
                keys = f'{value["keys"][0]} (Positional Argument)'
            else:
                keys = ', '.join(value['keys'])
            if 'action' in value and value['action'] == 'store_true':
                parameter_type = f"**Type**: `bool`"
                default = f"**Default**: `False`"
            elif 'action' in value and value['action'] == 'append':
                parameter_type = f"**Type**: `str` (may be supplied multiple times)"
                default = f"**Default**: `[]`"
            else:
                parameter_type = f"**Type**: `{value['type']}`" if 'type' in value else ''
                default = f"**Default**: `{value['default']}`" if 'default' in value and value['default'] else ''
            template_line = f'''
### {name}

#### {keys} {{ #{key} }}

**Help**: {value["help"]}

{parameter_type}

{default}

---

'''
            fh.write(template_line)
    return

def create_tool_short_usage_markdown(tool, sub_dict):
    with open(f'./src/suite/{tool.lower()}/short_usage.md', 'w') as fh:
        tool = tool if tool != "Core" else ""
        fh.write(f'''
<div x-data="{{ open: false }}" style="margin-top: 2.5em;">
  <button
    @click="open = ! open"
    :aria-expanded="open"
    aria-controls="usage-parameters"
    style="font-size: 2rem;"
    x-text="`CRISPResso{tool} Parameter List ${{!open ? '(Show)' : '(Hide)'}}`"
  >CRISPResso{tool} Usage (Show/Hide)</button>
  <p x-show="open" id="usage-parameters">
    CRISPResso{tool}{' '.join(f'<a href="parameters.md#{key}"><code>‑‑{key}</code></a>' for key, value in sub_dict.items() if value['help'] != 'SUPPRESS')}
  </p>
</div>
''')


if __name__ == '__main__':
    args_dict = download_and_parse_args_json()
    tools = ['Core', 'Batch', 'Pooled', 'WGS', 'Compare', 'Meta']
    for tool in tools:
        sub_dict = get_tool_dict(args_dict, tool)
        create_tool_parameter_markdown(tool, sub_dict)
        create_tool_short_usage_markdown(tool, sub_dict)
