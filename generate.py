import urllib.request
import json
import os
import re

VERSIONS = ['v2.3.0', 'v2.3.1', 'v2.3.2', 'v2.3.3']

def download_and_parse_args_json(version, json_file_name='args.json'):
    json_url = f'https://raw.githubusercontent.com/pinellolab/CRISPResso2/{version}/CRISPResso2/args.json'
    with urllib.request.urlopen(json_url) as fh:
        response = fh.read().decode('utf-8')
        return json.loads(response)


def loop_over_args_json(args_dict, version):
    args = download_and_parse_args_json(version)
    for key, value in args.items():
        print(key, value)


def get_tool_dict(args_dict, tool_name):
    sub_dict = {}
    for key, value in args_dict["CRISPResso_args"].items():
        if tool_name in value["tools"]:
            sub_dict[key] = value
    return sub_dict


def create_parameter_markdown(args_dict, version):
    args = args_dict['CRISPResso_args']
    with open(f'./{version}/src/parameters.md', 'w') as fh:
        fh.write('# CRISPResso Suite Parameters\n\n')
        for key, value in args.items():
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
            tool_list = [f"[{tool}](./{tool.lower()}/tool.md)" for tool in value['tools']]
            tools = f"**Tools**: {', '.join(tool_list)}"
            template_line = f'''
### {name}

#### {keys} {{ #{key} }}

**Help**: {value["help"]}

{parameter_type}

{default}

{tools}

'''
            fh.write(template_line)
    return


def create_tool_short_usage_markdown(version, tool, sub_dict):
    directory_path = f'./{version}/src/{tool.lower()}'
    os.makedirs(directory_path, exist_ok=True)
    with open(f'./{version}/src/{tool.lower()}/short_usage.md', 'w') as fh:
        tool = tool if tool != "Core" else ""
        fh.write(f'''
<div x-data="{{ open: false }}" style="margin-top: 2.5em;">
  <button
    @click="open = ! open"
    :aria-expanded="open"
    aria-controls="usage-parameters"
    style="font-size: 2rem;"
    x-text="`CRISPResso{tool} Parameter List ${ '{' }open ? '(Hide)' : '(Show)'{ '}' }`"
  ></button>
  <p x-show="open" id="usage-parameters">
    CRISPResso{tool}{' '.join(f'<a href="../parameters.md#{key}"><code>‑‑{key}</code></a>' for key, value in sub_dict.items() if value['help'] != 'SUPPRESS')}
  </p>
</div>
''')


def get_changelog():
    #changelog_url = f'https://raw.githubusercontent.com/pinellolab/CRISPResso2/{version}/CHANGELOG.md'
    changelog_url = 'https://raw.githubusercontent.com/edilytics/CRISPResso2/refs/heads/sam/changelog/CHANGELOG.md'
    with urllib.request.urlopen(changelog_url) as fh:
        response = fh.read().decode('utf-8')
        return response


def write_changelog(version, idx):
    changelog = get_changelog()
    previous_version = VERSIONS[idx - 1] if idx > 0 else "v2.2.14"
    pattern = rf"^## ({re.escape(version)}\s+-.*)$"
    prev_pattern = rf"^## ({re.escape(previous_version)}\s+-.*)$"

    match = re.search(pattern, changelog, flags=re.MULTILINE)
    if not match:
        raise ValueError(f"Could not find version header for {version} in v2.3.3 changelog")

    prev_match = re.search(prev_pattern, changelog, flags=re.MULTILINE)
    if not prev_match:
        raise ValueError(f"Could not find previous version header for {previous_version} in v2.3.3 changelog")
    start_index = match.start()
    end_index = prev_match.start()
    trimmed = changelog[start_index:end_index]

    changelog = "# Changelog\n\n" + trimmed
    with open(f'./{version}/src/changelog.md', 'w') as fh:
        fh.write(changelog)


if __name__ == '__main__':
    for version_idx in range(len(VERSIONS)):
        version = VERSIONS[version_idx]
        args_dict = download_and_parse_args_json(version)
        #Create markdown for parameters (all tools) with which tool they apply to
        create_parameter_markdown(args_dict, version)
        #Create changelog markdown
        changelog = get_changelog()
        with open(f'./src/changelog.md', 'w') as fh:
            fh.write(changelog)
        write_changelog(version, version_idx)
        #Create tool specific pages with the examples, usage, and parameters only for that tool
        tools = ['Core', 'Batch', 'Pooled', 'WGS', 'Compare', 'Meta']
        for tool in tools:
            sub_dict = get_tool_dict(args_dict, tool)
            create_tool_short_usage_markdown(version, tool, sub_dict)
