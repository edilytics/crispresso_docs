import urllib.request
import json

def download_and_parse_args_json(json_url='https://raw.githubusercontent.com/pinellolab/CRISPResso2/master/CRISPResso2/args.json', json_file_name='args.json'):
    with urllib.request.urlopen(json_url) as fh:
        response = fh.read().decode('utf-8')
        return json.loads(response)


def loop_over_args_json(args_dictionary):
    args = download_and_parse_args_json()
    for key, value in args.items():
        print(key, value)

if __name__ == '__main__':
    args_dictionary = download_and_parse_args_json()
    loop_over_args_json(args_dictionary)
   